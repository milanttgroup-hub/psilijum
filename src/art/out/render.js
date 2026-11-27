
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for (const [n,w,h] of [["hero", 1200, 1000], ["cover-hleb", 1200, 800], ["cover-lepinje", 1200, 800], ["cover-napitak", 1200, 800], ["cover-palacinke", 1200, 800], ["cover-puding", 1200, 800]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 await p.goto('file:///home/user/psilijum/src/art/out/'+n+'.html');await p.waitForTimeout(300);
 await p.screenshot({path:'/home/user/psilijum/src/art/out/'+n+'.png'});await p.close();}
await b.close()})();