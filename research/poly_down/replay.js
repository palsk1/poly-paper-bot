// Streaming local replay of public recordings. No network or order API.
'use strict'
const fs = require('fs'), zlib = require('zlib')
const [, , file, key] = process.argv
if (!/^\d{8}$/.test(key)) throw Error('UTC date expected')
const start = Date.parse(key.replace(/^(....)(..)(..)$/, '$1-$2-$3')+'T00:00:00Z') / 1000
const books = [], spots = {bn:[], cb:[]}, prints = new Map(), outcomes = {}, rounds = new Set()
let latest = 0
function collect(line) {
  const x = JSON.parse(line)
  if (x.c && x.c!=='btc') return
  const i = Math.ceil(x.r/1000)-start
  if (!(i>=0 && i<=86400)) return
  latest = Math.max(latest,x.r)
  if (x.k==='bn'||x.k==='cb') {
    const p=spots[x.k]
    if (x.p>0 && (!p[i] || p[i].r<=x.r)) p[i]={r:x.r, value:Math.log(x.p)*10000}
  } else if (x.k==='res' && typeof x.up_won==='boolean') {
    outcomes[x.w] = x.up_won
  } else if (x.k==='kres' && typeof x.yes==='boolean') {
    outcomes[x.t] = x.yes ? 'yes':'no'
  } else if (x.k==='bk' && x.o==='Up' && Math.floor(x.r/300000)*300===x.w) {
    if (!books[i] || books[i].r<=x.r) books[i]=x
    rounds.add(x.w)
  } else if (x.k==='tr' && ['BUY','SELL'].includes(x.sd) && ['Up','Down'].includes(x.o)) {
    if (!prints.has(x.w)) prints.set(x.w,[])
    const up=(x.o==='Up')===(x.sd==='BUY')
    prints.get(x.w).push([x.r,Number(x.e||x.r),up,x.o==='Up'?x.p:1-x.p,x.s,x.o=== 'Down' && x.sd==='BUY'])
  }
}

function prepare(p) {
  const change=[], vol=[]
  let total=0, count=0
  for (let i=0;i<86400;i++) {
    if (!p[i] && p[i-1] && (start+i)*1000-p[i-1].r<=5000) p[i]=p[i-1]
    if (p[i] && p[i-10]) {
      change[i]=(p[i].value-p[i-10].value)**2
      total+=change[i]
      count++
    }
    if (change[i-900]!==undefined) {total-=change[i-900]; count--}
    if (count>=750) vol[i]=Math.sqrt(Math.max(0,total)/count/10)
  }
  for (let base=0;base<86400;base+=300) {
    const values=p.slice(Math.max(0,base-60),base).filter(Boolean)
    if (values.length<55) continue
    const ref=values.reduce((sum,v)=>sum+v.value,0)/values.length
    for (let i=base+20;i<=base+200;i++) {
      if (!p[i] || vol[i]===undefined || (start+i)*1000-p[i].r>1000) continue
      const z=(p[i].value-ref)/Math.hypot(vol[i]*Math.sqrt(260-(i-base)),1.5)
      p[i]={...p[i],chance:1/(1+Math.exp(-1.7*Math.max(-10,Math.min(10,z))))}
    }
  }
}

function quote(i) {
  const b=books[i]
  if (b && b.w===start+i-i%300 && (start+i)*1000-b.r<=500 && b.bb>0 && b.bb<b.ba &&
      b.ba<1 && b.bs>0 && b.as>0) return b
}
function good(i) {
  const b=quote(i)
  return b && b.ba-b.bb<=.020001 && spots.bn[i]?.chance!==undefined && spots.cb[i]?.chance!==undefined
}
function qualifies(i,up) {
  if (!good(i)||!good(i-60)) return false
  const b=books[i], old=books[i-60], opposite=up ? 1-b.bb:b.ba
  const sign=up ? 1:-1
  return opposite>=.149999 && opposite<=.500001 &&
    sign*(b.bb+b.ba-old.bb-old.ba)/2>=.149999 &&
    Object.values(spots).every(p=>sign*(p[i].chance-p[i-60].chance)>=.10)
}
function simulate(base) {
  const w=start+base
  const tr=(prints.get(w)||[]).sort((a,b)=>a[0]-b[0])
  let cursor=0
  // Both observations must be in seconds 90..200, three seconds apart.
  for(let i=base+93;i<=base+200;i++) {
    const now=(start+i)*1000
    while(cursor<tr.length && tr[cursor][0]<=now) cursor++
    const last=tr[cursor-1]
    if (!last || now-last[0]>1000 || last[0]<last[1] || last[0]-last[1]>500) continue
    for(const up of [true,false]) {
      if (!qualifies(i,up) || !qualifies(i-3,up)) continue
      const depth=b=>up?b.as:b.bs, ask=b=>up?b.ba:1-b.bb
      if (depth(books[i])<20) continue
      const cap=Number((ask(books[i])+.02).toFixed(6))
      const eligible=(t,p)=>t[2]===up && (up?t[3]:1-t[3])<=p+1e-8
      // Exactly one fresh candidate per market, even if it fails the next test.
      const prior=tr.filter(t=>now-250<=t[0] && t[0]<now && eligible(t,cap))
      const quantity=rows=>rows.reduce((n,t)=>n+t[4],0)
      if (quantity(prior)<10) return null
      const o={w,sec:i-base,up,cap,depth:depth(books[i]),prior:quantity(prior),
               direct:quantity(prior.filter(t=>t[5])),lag:last[0]-last[1],fills:{}}
      for (const delay of [5,7,10]) {
        const b=quote(i+delay)
        if (!b || ask(b)>cap+1e-8 || depth(b)<20) continue
        const price=Number(Math.min(ask(b)+.01,cap).toFixed(6))
        const at=now+delay*1000
        const size=(a,z)=>quantity(tr.filter(t=>a<=t[1] && t[1]<z && eligible(t,price)))
        const volume=Math.min(size(at-1000,at),size(at,at+1000))
        o.fills[delay]={price,volume,depth:depth(b)}
      }
      return o
    }
  }
}
async function main() {
  let rest=''
  const stream=fs.createReadStream(file).pipe(zlib.createGunzip({chunkSize:262144}))
  const prefix=/^\{"k":"(?:bk|bn|cb|res|kres|tr)"/
  for await (const buf of stream) {
    const data=rest+buf.toString('utf8'), end=data.lastIndexOf('\n')+1
    rest=data.slice(end)
    for (const line of data.slice(0,end).split('\n')) if(prefix.test(line)) collect(line)
  }
  if(prefix.test(rest)) collect(rest)
  for (const p of Object.values(spots)) prepare(p)
  for (let i=1;i<86400;i++) if (!books[i] && books[i-1] && (start+i)*1000-books[i-1].r<=500)
    books[i]=books[i-1]
  const orders=[]
  let coverage=0
  for (let i=0;i<86400;i+=300) {
    if (!rounds.has(start+i)) continue
    if (Array.from({length:111},(_,k)=>good(i+90+k)).filter(Boolean).length>=1) coverage++
    const o=simulate(i)
    if(o) orders.push(o)
  }
  process.stdout.write(JSON.stringify({latest,coverage,rounds:rounds.size,orders,outcomes}))
}
main().catch(e=>{console.error(e);process.exitCode=1})
