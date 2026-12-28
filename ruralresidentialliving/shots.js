// Renders guide crops and the share image from src/map.svg into src/img (run after build.py, then build again)
const {chromium}=require('playwright'),fs=require('fs');const F=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:960,height:480}});const svg=fs.readFileSync(__dirname+'/src/map.svg','utf8');fs.mkdirSync('/tmp/crops',{recursive:true});
for(const [n,cx,cy] of F){const w=420,h=210,x=Math.min(Math.max(cx-w/2,0),1200-w),y=Math.min(Math.max(cy-h/2,0),700-h);
await p.setContent('<style>body{margin:0}svg{display:block;width:960px;height:480px}</style>'+svg.replace('0 0 1200 700',`${x} ${y} ${w} ${h}`));await p.screenshot({path:`/tmp/crops/${n}.png`})}
await p.setViewportSize({width:1200,height:630});await p.setContent('<style>body{margin:0}svg{display:block;width:1200px}</style>'+svg);await p.screenshot({path:'/tmp/crops/og.png'});await b.close()})()
