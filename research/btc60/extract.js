// Public speed-data recordings. Keep source times strictly before the decision.
'use strict'
const fs = require('fs'), zlib = require('zlib')
const [, , file, day] = process.argv
if (!/^\d{8}$/.test(day)) throw Error('UTC day required')
const start = Date.parse(day.replace(/^(....)(..)(..)$/, '$1-$2-$3')+'T00:00:00Z') / 1000
const types = ['bn','kr','cb','bs','cl']
const prices = types.map(() => new Float64Array(86400))
const times = types.map(() => new Float64Array(86400))
const events = new Map(), books = new Map()
function read(line) {
  const x = JSON.parse(line), i = Math.floor(x.r/1000)-start
  if (!(i>=0 && i<86400)) return
  const j = types.indexOf(x.k)
  if (j>=0) {
    if (x.p>0 && x.r>=times[j][i]) {
      prices[j][i]=x.p
      times[j][i]=x.r
    }
  } else if (x.t?.startsWith('KXBTC15M-')) {
    if (x.k==='kw' && x.strike>0 && x.r<=1000*(x.close-60)
        && (!events.has(x.t) || events.get(x.t).r>x.r)) events.set(x.t,x)
    if (x.k==='kb' && i%900>=837 && i%900<=847) {
      if (!books.has(x.t)) books.set(x.t,[])
      books.get(x.t).push([x.yb,x.nb,x.ys,x.ns,x.r/1000])
    }
  }
}
async function extract(){
  let rest=''
  const stream=fs.createReadStream(file).pipe(zlib.createGunzip({chunkSize:262144}))
  for await (const buf of stream) {
    const data=rest+buf.toString('utf8'), end=data.lastIndexOf('\n')+1
    rest=data.slice(end)
    for (const [line] of data.slice(0,end).matchAll(/^\{"k":"(?:kb|kw|bn|kr|cb|bs|cl)".*$/gm)) read(line)
  }
  if (/^\{"k":"(?:kb|kw|bn|kr|cb|bs|cl)"/.test(rest)) read(rest)
  for (let j=0;j<5;j++) for(let i=1;i<86400;i++){
    if (!times[j][i]) {
      times[j][i]=times[j][i-1]
      prices[j][i]=prices[j][i-1]
    }
  }
  const age=(j,i)=>start+i-Math.floor(times[j][i]/1000)
  const rows=[], seen=[]
  for(const [ticker,x] of events){
    const c=x.close-start, last=c-61
    if (!(c>=960 && c<=86400 && c%900===0)) continue
    seen.push(ticker)
    if (age(0,last)>5) continue
    let ok=true
    for(let i=c-960;i<=last;i++) if(age(0,i)>30) ok=false
    if (!ok) continue
    const usd=prices.slice(1).map(p=>p[last]).filter((p,i)=>p>0 && age(i+1,last)<=10).sort((a,b)=>a-b)
    if (usd.length<2) continue
    const spot=(usd[Math.floor((usd.length-1)/2)]+usd[Math.floor(usd.length/2)])/2
    let rv=0
    for(let i=last-715;i<=last;i+=5) rv+=Math.log(prices[0][i]/prices[0][i-5])**2
    if (!(rv>0)) continue
    const quotes=(books.get(ticker)||[]).sort((a,b)=>a[4]-b[4])
    const d=x.close-60
    const first=quotes.filter(b=>b[4]<=d).at(-1)
    if (!first || d-first[4]>2) continue
    rows.push({ticker,d,strike:x.strike,spot,sigma:Math.sqrt(rv/720),first,
               later:quotes.filter(b=>b[4]>d && b[4]<=d+7)})
  }
  process.stdout.write(JSON.stringify({seen,rows}))
}
extract().catch(e=>{console.error(e);process.exitCode=1})
