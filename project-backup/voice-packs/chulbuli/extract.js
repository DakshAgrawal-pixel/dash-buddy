const fs=require('fs');const h=fs.readFileSync('/home/user/dash-buddy/index.html','utf8');
const grab=(a,b)=>{const i=h.indexOf(a);return h.slice(i,h.indexOf(b,i))};
const src=grab('const LINES = {','function log(')+grab('const BLINES','let vzBase')+grab('const VLINES','let lastSass');
const o=new Function('$','document',src+';return {EN,HD,HI,SWEAR,SASS,SPEAK}')(()=>({value:'en'}),{});
const flat=x=>x==null?[]:typeof x==='string'?[x]:Array.isArray(x)?x.flatMap(flat):Object.values(x).flatMap(flat);
const memes=JSON.parse(fs.readFileSync('/home/user/dash-buddy/audio/memes.json')).slots;
const out={en:[...new Set([...flat(o.EN),...flat(o.SWEAR.en),...flat(o.SASS.en)])],hd:[...new Set([...flat(o.HD),...flat(o.SWEAR.hd),...flat(o.SASS.hd)])],meme:Object.values(memes).flat().map(m=>m.hd)};
fs.writeFileSync('/home/user/tts/lines.json',JSON.stringify(out,null,1));console.log(Object.entries(out).map(([k,v])=>k+' '+v.length));
