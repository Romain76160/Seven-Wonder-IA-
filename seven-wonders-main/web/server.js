const modal={close(){}}
let humans,chosen,queued
function init(n,h,r,edition=5,mask=0){
 replaying=true
 size=n
 humans=h
 chosen=Array(h).fill(null)
 queued=Array(h).fill(null)
 start(r,false,edition,mask)
}
function phase(){
 return chosen.includes(null)?'face':t===18?'done':waiting?(waiting.last?'last':'discard'):'move'
}
function resolve(){
 if(!queued.includes(null)){
  commands=queued
  play(...commands[0])
  queued=Array(humans).fill(null)
 }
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
   if(lastPower().i!==i||data.k>3||!lastOptions(players[i],hands[i][0])[data.k])return false
   lastCard(data.k)
  }else{
   if(waiting.owner.i!==i||!waiting.choices[data.k])return false
   recover(data.k)
  }
  return true
 }
 if((data.step||'')!==(ext?.step||''))return false
 if(cmd==='undo'&&queued[i]){queued[i]=null;return true}
 const route=data.route??0
 if(cmd!=='move'||queued[i]||!Number.isInteger(data.k)||!Number.isInteger(data.a)||!Number.isInteger(route))return false
 const x=hands[i][data.k]
 if(!x||!ways(players[i],x,data.a)[route])return false
 queued[i]=[data.k,data.a,route]
 resolve()
 return true
}
function automate(indices){
 const phaseBefore=phase(),before=t
 for(const i of JSON.parse(indices)){
  if(t!==before||phase()!==phaseBefore)break
  if(phaseBefore==='face')act(i,'face',{b:players[i].b})
  if(phaseBefore==='last'||phaseBefore==='discard'){
   act(i,'bonus',{turn:t,k:phaseBefore==='last'?2:0})
  }
  if(phaseBefore==='move'&&!queued[i]){
   const k=Math.floor(random()*hands[i].length),opts=options(players[i],hands[i][k])
   act(i,'move',{step:ext?.step,turn:t,k,a:opts[1]&&random()<.3?1:opts[0]?0:opts[1]?1:2})
  }
 }
}
function view(i){
 if(chosen.includes(null))return {edition:record.version,city:players[i].id,faceB:players[i].b,ready:chosen[i]!==null,count:chosen.filter(x=>x!==null).length}
 const order=players.map((_,j)=>(i+j)%size)
 const bonus=waiting?.last?lastPower().i===i?'last':null:waiting?.owner.i===i?waiting.choices:null
 return {edition:record.version,extensions:ext?{mask:ext.mask,step:ext.step,projects:ext.projects,reserve:[ext.reserve[i]||[]]}:null,t,players:order.map((k,j)=>({...players[k],i:j,seat:k+1,human:k<humans,played:!!queued[k]||!!waiting})),
 hand:hands[i],pile:discard,bonus,canUndo:!!queued[i]&&!waiting,locked:!!waiting||!!queued[i],count:queued.filter(Boolean).length}
}
function checkpoint(){
 const pending=waiting&&!waiting.last?{i:waiting.owner.i,ids:waiting.choices.map(x=>discard.indexOf(x)),moves:waiting.moves}:waiting
 return JSON.stringify({humans,chosen,queued,commands,players,hands,seed,record,t,msg,cities,size,discard,ext,pending})
}
function restore(raw){
 const state=JSON.parse(raw)
 ;({humans,chosen,queued,commands,players,hands,seed,record,t,msg,cities,size,discard,ext}=state)
 if(ext?.step==='hire')ext.reserve=hands
 replaying=true
 const w=state.pending
 waiting=w&&!w.last?{owner:players[w.i],choices:w.ids.map(j=>discard[j]),moves:w.moves}:w
}
function clockKey(){return t+'-'+phase()+(ext?.step||'')}
