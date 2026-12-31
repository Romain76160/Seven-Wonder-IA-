const modal={close(){}}
let humans,chosen,queued
function init(n,h,r){
 replaying=true
 size=n
 humans=h
 chosen=Array(h).fill(null)
 queued=Array(h).fill(null)
 start(r)
}
function act(i,cmd,data){
 if(cmd==='face'){
  if(chosen[i]!==null||typeof data.b!=='boolean')return false
  players[i].b=chosen[i]=data.b
  return true
 }
 if(chosen.includes(null)||t>=18||data.turn!==t)return false
 if(waiting){
  if(cmd!=='bonus'||!Number.isInteger(data.k)||data.k<0)return false
  if(waiting.last){
   if(lastPower().i!==i||data.k>2||!options(players[i],hands[i][0])[data.k])return false
   lastCard(data.k)
  }else{
   if(waiting.owner.i!==i||!waiting.choices[data.k])return false
   recover(data.k)
  }
  return true
 }
 if(cmd!=='move'||queued[i]||!Number.isInteger(data.k)||!Number.isInteger(data.a))return false
 const x=hands[i][data.k]
 if(!x||!options(players[i],x)[data.a])return false
 queued[i]=[data.k,data.a]
 if(!queued.includes(null)){
  commands=queued
  play(...commands[0])
  queued=Array(humans).fill(null)
 }
 return true
}
function view(i){
 if(chosen.includes(null))return {city:players[i].id,faceB:players[i].b,ready:chosen[i]!==null,count:chosen.filter(x=>x!==null).length}
 const order=players.map((_,j)=>(i+j)%size)
 const bonus=waiting?.last?lastPower().i===i?'last':null:waiting?.owner.i===i?waiting.choices:null
 return {t,players:order.map((k,j)=>({...players[k],i:j,seat:k+1,human:k<humans})),
 hand:hands[i],bonus,locked:!!waiting||!!queued[i],count:queued.filter(Boolean).length}
}
