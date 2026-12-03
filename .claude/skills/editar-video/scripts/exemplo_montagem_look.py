import subprocess, json
# (arquivo, inicio, fim, branco de entrada medido p99)
SEG=[("IMG_5637",0.0,1.4,225),("IMG_5638",0.0,2.4,231),("IMG_5636",4.4,5.6,163),("IMG_5639",3.0,5.0,163),
     ("IMG_1461",1.0,3.0,"TM"),("IMG_5636",5.4,7.0,174),("IMG_5635",5.6,7.1,149),("IMG_5638",2.4,3.6,193),("IMG_5637",1.4,2.4,193)]
GRADE=("curves=all='0/0 0.06/0.04 0.5/0.55 0.92/0.96 1/1',"
       "colorbalance=rs=0.015:bs=-0.02:rm=0.02:bm=-0.025:rh=0.01:bh=-0.01,"
       "eq=saturation=1.06,unsharp=5:5:0.55:5:5:0")
import sys
TMW=float(sys.argv[1]) if len(sys.argv)>1 else 120
t=0; mapa=[]
with open("partes/lista.txt","w") as L:
    for i,(f,a,b,w) in enumerate(SEG):
        pre=""
        if w=="TM":
            pre="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
            w=TMW
        wp=min(1.0,(w+8)/255); bp=0.03
        vf=(pre+f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,"
            f"colorlevels=rimin={bp}:gimin={bp}:bimin={bp}:rimax={wp:.3f}:gimax={wp:.3f}:bimax={wp:.3f},{GRADE},format=yuv420p")
        out=f"partes/p{i:02d}.mp4"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-threads","2","-ss",str(a),"-to",str(b),"-i",f+".mov","-vf",vf,
          "-af","aresample=48000","-ac","2","-c:v","libx264","-crf","16","-preset","veryfast","-c:a","aac","-b:a","192k",out],check=True)
        L.write(f"file 'p{i:02d}.mp4'\n"); mapa.append((f,round(t,2),round(t+b-a,2))); t+=b-a
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","partes/lista.txt","-c","copy","base.mp4"],check=True)
json.dump(mapa,open("mapa.json","w")); print(mapa,"total",round(t,2))
