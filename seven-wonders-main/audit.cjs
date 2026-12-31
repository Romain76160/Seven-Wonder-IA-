// Exécuter depuis seven-wonders-main après génération de web/engine.js.
const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')
vm.runInNewContext(fs.readFileSync('web/engine.js','utf8') + `
assert.equal(Object.keys(catalogue2020).length,77)
assert.equal(catalogue2020.temple.e,'4')
assert.equal(catalogue2020.pantheon.links.join(),'altar')
assert.equal(catalogue2020.statue.links.join(),'pawnshop')
assert.equal(catalogue2020.gardens.links.join(),'theater')
for(let n=3;n<=7;n++){
 init(n,1,123)
 for(let age=0;age<3;age++){
  const cards=pack(age)
  assert.equal(cards.length,7*n)
  const purple=cards.filter(x=>color(x.e)==='violette')
  assert.equal(new Set(purple.map(x=>x.id)).size,age===2?n+2:0)
  for(const id of Object.keys(counts2020[age])){
   assert.equal(cards.filter(x=>x.id===id).length,sizes2020[age][id][n-3],id)
  }
 }
}
for(const x of Object.values(catalogue2020)){
 for(const id of x.children)assert.ok(catalogue2020[id]?.links.includes(x.id),x.id)
 for(const id of x.links)assert.ok(catalogue2020[id]?.children.includes(x.id),x.id)
}
for(let id=0;id<7;id++)for(const b of [true,false]){
 const p={...players[0],id,b}
 costs(p).forEach((cost,i)=>{
  assert.ok(cost && reward(p,i))
  assert.ok(Number.isFinite(total({...p,level:i+1})))
 })
}
const p=players[0]
Object.assign(p,{id:6,b:false,level:2,cards:[]})
assert.equal(options(p,catalogue2020.palace)[0][0],0)
p.cards.push(catalogue2020.altar)
assert.equal(olympiaGift(p,catalogue2020.palace),false)
p.b=true
for(t=0;t<18;t++)assert.equal(olympiaGift(p,catalogue2020.palace),[0,5].includes(t%6))
p.id=4;p.level=1
assert.equal(lastPower(),p)
p.level=2
assert.equal(guildValue(p,'décorateurs'),7)
p.cards=[catalogue2020.castrum,catalogue2020.ludus]
p.gold=0
income(p,catalogue2020.ludus)
assert.equal(p.gold,3)
assert.equal(bonus(p),1)
for(const v of [4,5]){
 start(842,true,v)
 const snapshot=checkpoint()
 restore(snapshot)
 assert.equal(modern(),v===5)
 assert.equal(startingResource(4),v===5?'B':'A')
 assert.equal(startingResource(6),v===5?'A':'B')
 assert.equal(hands[0].length,7)
 assert.equal(pack(2).length,49)
}
for(const [age,group] of counts2020.entries())for(const id of Object.keys(group)){
 const x=catalogue2020[id]
 console.log([age+1,id,x.n,sizes2020[age][id].join('/'),x.e,x.children.join(',')].join(' | '))
}
for(const x of Object.values(catalogue2020))if(color(x.e)==='violette')console.log('Guilde | '+x.n)
`, {assert,console})
