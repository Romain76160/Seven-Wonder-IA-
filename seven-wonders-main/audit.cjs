// Exécuter depuis seven-wonders-main après génération de web/engine.js.
const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')
vm.runInNewContext(fs.readFileSync('web/engine.js','utf8') + `
for(let n=3;n<=7;n++){
 init(n,1,123)
 for(let age=0;age<3;age++){
  const cards=pack(age)
  assert.equal(cards.length,7*n)
  const purple=cards.filter(x=>color(x.e)==='violette')
  assert.equal(new Set(purple.map(x=>x.id)).size,age===2?n+2:0)
  for(const id of Object.keys(counts[age])){
   assert.equal(cards.filter(x=>x.id===id).length,deckSizes[age][id][n-3],id)
  }
 }
}
for(const x of Object.values(catalogue)){
 for(const id of x.children)assert.ok(catalogue[id]?.links.includes(x.id),x.id)
 for(const id of x.links)assert.ok(catalogue[id]?.children.includes(x.id),x.id)
}
for(let id=0;id<7;id++)for(const b of [true,false]){
 const p={...players[0],id,b}
 costs(p).forEach((cost,i)=>{
  assert.ok(cost && reward(p,i))
  assert.ok(Number.isFinite(total({...p,level:i+1})))
 })
}
for(const [age,group] of counts.entries())for(const id of Object.keys(group)){
 const x=catalogue[id]
 console.log([age+1,id,x.n,deckSizes[age][id].join('/'),x.e,x.children.join(',')].join(' | '))
}
for(const x of Object.values(catalogue))if(color(x.e)==='violette')console.log('Guilde | '+x.n)
`, {assert,console})
