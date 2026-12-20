/* Offline extract from a single speed-data UTC day. Input must be YYYYMMDD.json.gz */
const fs=require('fs'), path=require('path'), zlib=require('zlib'), rl=require('readline')
const file=process.argv[2]
if(!/^\d{8}\.json\.gz$/.test(path.basename(file)))throw Error('Use YYYYMMDD.json.gz')
const out=file.slice(0,-3)
parse({file,out})
async function parse({file,out}){
 const events=new Map(),prices={},results={},start=Date.parse(path.basename(out,'.json').replace(/^(....)(..)(..)$/, '$1-$2-$3')+'T00:00:00Z')/1000
 const stream=rl.createInterface({input:fs.createReadStream(file).pipe(zlib.createGunzip()),crlfDelay:Infinity})
 for await(const l of stream){
   if(!/"k":\s*"(kw|kb|kres|bn|ax)"/.test(l))continue
   const x=JSON.parse(l)
   if(x.k==='kres') continue
   if(x.k==='kw'&&['KXBTC15M','KXETH15M'].includes(x.sr)&&x.r/1000<=x.close-180&&!events.has(x.t)) events.set(x.t,{end:x.close,asset:x.sr.slice(2,-3),id:x.t})
   if(x.k==='kb'){
     const e=events.get(x.t);if(!e)continue
     for(const t of [-30,0,1,2,3,5])if(x.r/1000<=e.end-180+t)e[t]=[x.yb,x.nb,x.ys,x.ns,x.r/1000]
   }
   if(x.k==='bn'||x.k==='ax'){
     const p=prices[x.s||'BTC']??=new Float64Array(86400)
     p[Math.floor(x.r/1000)-start]=x.p
   }
 }
 for(const p of Object.values(prices)){
   let last=-100
   for(let i=0;i<p.length;i++)if(p[i])last=i;else if(i-last<=30)p[i]=p[last]
 }
 const rows=[]
 for(const e of events.values()){
   const p=prices[e.asset],d=e.end-180-start
   if(!p||d<780||d>=86400||!e[0]||!e[-30])continue
   const a=p.slice(d-780,d)
   if(a.some(x=>x<=0))continue
   const ref=a.slice(0,60).reduce((a,b)=>a+b)/60
   let rv=0,short=0
   for(let j=64;j<780;j+=5){
     const v=Math.log(a[j]/a[j-5])**2
     rv+=v;if(j>=720)short+=v
   }
   const sigma=Math.sqrt(rv/720)
   if(!sigma)continue
   rows.push({...e,z:Math.log(a[779]/ref)/sigma/Math.sqrt(140),sigma,v:Math.sqrt(short*12/rv),mom:Math.log(a[779]/a[749])/sigma/Math.sqrt(30)})
 }
 console.log(out,events.size,rows.length,Object.keys(results).length)
 fs.writeFileSync(out,JSON.stringify({rows,results,events:events.size}))
}

