const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [f,c,o] of [['foto1.jpg','l','loja-aberta-1.jpg'],['foto2.jpg','d','loja-aberta-2.jpg']]){
await p.goto('file://'+process.cwd()+'/s.html?f='+f+'&c='+c);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.screenshot({path:o,type:'jpeg',quality:93});}await b.close();})();
