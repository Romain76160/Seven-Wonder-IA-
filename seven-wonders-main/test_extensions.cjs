// Exécuter après avoir généré web/engine.js avec portable.py.
const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')
vm.runInNewContext(fs.readFileSync(__dirname+'/web/engine.js','utf8') + `
init(3,1,123,5,3)
const person=players[0]
for(const id of [7,8,9,10])for(const b of [true,false]){
 const p={...person,id,b,leaders:[9],tokens:[],built:[],level:0,cityPoints:0}
 for(const [i,cost] of costs(p).entries()){
  assert.ok(cost && reward(p,i))
  const choice=stageChoices(p)[0]
  p.level++
  buildExtra(p,{choice},{})
  assert.ok(Number.isFinite(total(p)))
 }
 if(id===9)assert.ok(p.cityPoints>=8)
 if(id===10)assert.equal(leaderFee(p,9),b?2:0)
}
init(3,1,77,5,2)
ext.projects=[3,7,10]
players.forEach(p=>p.joined.push(3))
complete(3);complete(3)
assert.ok(players.every(p=>p.gold===7))
settleProject(10)
assert.ok(players.every(p=>p.gold===7 && p.debt===5))
for(const edition of [4,5])for(const mask of [1,2,3])for(let n=3;n<=7;n++)for(let seed0=1;seed0<=3;seed0++){
 init(n,2,seed0*1001,edition,mask)
 act(0,'face',{b:true});act(1,'face',{b:true})
 let stepN=0
 while(t<18&&stepN++<50){
  restore(checkpoint())
  for(let i=0;i<2;i++){
   const ph=phase()
   if(waiting){
    const who=waiting.last?lastPower():waiting.owner
    if(!act(who.i,'bonus',{k:waiting.last?2:0,turn:t}))throw Error('bonus')
    break
   }
   const x=hands[i][0],p=players[i],opts=options(p,x)
   const a=opts[1]&&!ext?.step?1:opts[0]?0:opts[1]?1:2
   if(!act(i,'move',{k:0,a,step:ext?.step,turn:t,route:ways(p,x,a).length-1}))throw Error('move')
  }
 }
 if(t!==18||players.some(p=>!Number.isFinite(total(p))||p.gold<0))throw Error('state '+[n,t,mask,edition,seed0])
}
console.log('90 parties en salon vérifiées')
for(const v of [4,5])for(let n=3;n<=7;n++)for(const mask of [1,2,3])for(let z=0;z<4;z++){
 size=n;commands=null;replaying=true;start(8127*z+n,z%2===0,v,mask)
 while(t<18){
  const x=hands[0][0],p=players[0],o=options(p,x)
  const a=o[1]?1:o[0]?0:2
  play(0,a,ways(p,x,a).length-1)
  if(waiting?.last)lastCard(2)
  else if(waiting)recover(0)
 }
 const prev=JSON.stringify(players)
 const r=record
 start(r.seed,r.b,v,mask)
 for(const [k,a,pick,route] of r.moves){
  play(k,a,route)
  if(waiting?.last)lastCard(pick)
  else if(waiting)recover(pick)
 }
 if(JSON.stringify(players)!==prev)throw Error('replay '+[n,z,mask,v])
}
console.log("120 solo OK")

`,{assert,console})
