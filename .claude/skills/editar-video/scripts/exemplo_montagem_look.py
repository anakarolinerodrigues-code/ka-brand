import subprocess, json, sys
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
GRADE=("curves=all='0/0 0.06/0.04 0.5/0.55 0.92/0.96 1/1',"
       "colorbalance=rs=0.015:bs=-0.02:rm=0.02:bm=-0.025:rh=0.01:bh=-0.01,eq=saturation=1.06,unsharp=5:5:0.55:5:5:0")
W={"IMG_5637":200,"IMG_5638":231,"IMG_5636":168,"IMG_1461":125,"IMG_5635":149,"IMG_5639":163}
# ("v", arquivo, ini, fim, zoom0, zoom1, ancora_y) | ("f", foto, dur)
SEQ=[("v","IMG_5637",0.0,2.4,1.06,1.16,0.45),("f","IMG_5813",0.4),("f","IMG_5807",0.4),
     
     ("v","IMG_5636",4.2,5.7,1.16,1.22,0.6),("f","IMG_5814",0.4),
     ("v","IMG_1461",0.5,3.5,1.38,1.52,0.9),("f","IMG_5806",0.4),
     ("v","IMG_5639",0.3,2.1,1.18,1.28,0.6),("f","IMG_5812",0.4),
     ("v","IMG_5639",3.0,4.8,1.12,1.2,0.7)]
t=0; mapa=[]
with open("partes/lista2.txt","w") as L:
    for i,s in enumerate(SEQ):
        out=f"partes/q{i:02d}.mp4"
        if s[0]=="v":
            _,f,a,b,z0,z1,fy=s; n=int(round((b-a)*30)); w=W[f]; wp=min(1,(w+8)/255)
            pre=TM if f=="IMG_1461" else ""
            vf=(pre+f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,"
                f"colorlevels=rimin=0.03:gimin=0.03:bimin=0.03:rimax={wp:.3f}:gimax={wp:.3f}:bimax={wp:.3f},{GRADE},"
                f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*{fy}':d=1:s=1080x1920:fps=30,format=yuv420p")
            cmd=["ffmpeg","-nostdin","-y","-loglevel","error","-threads","2","-ss",str(a),"-to",str(b),"-i",f+".mov","-vf",vf,"-an"]
            d=b-a
        else:
            _,f,d=s; n=int(round(d*30))
            vf=(f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},scale=2160:3840,"
                f"zoompan=z='1.0+0.05*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30,"
                f"fade=in:st=0:d=0.12:color=white,format=yuv420p")
            cmd=["ffmpeg","-nostdin","-y","-loglevel","error","-i",f"fotos/{f}.jpg","-vf",vf,"-frames:v",str(n)]
        subprocess.run(cmd+["-c:v","libx264","-crf","16","-preset","veryfast","-r","30",out],check=True)
        L.write(f"file 'q{i:02d}.mp4'\n"); mapa.append((s[1],round(t,2),round(t+d,2))); t+=d
subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","concat","-safe","0","-i","partes/lista2.txt","-c:v","libx264","-crf","20","-preset","medium","-movflags","+faststart","KA_look1.mp4"],check=True)
json.dump(mapa,open("mapa2.json","w")); print(mapa,"total",round(t,2))
