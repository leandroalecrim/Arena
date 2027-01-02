// Source-confirmed messages; TEXT1 once/save, TEXT0/TEXT2 every movement entry.
'use strict';
const fs=require('fs'),path=require('path');
module.exports=function(map,config){
 const s=JSON.parse(fs.readFileSync(path.join(__dirname,'../doc/mapas/STONEKEEP_TEXT1_M02.json'),'utf8'));
 const expected=[3+3*(89-s.original[0]),3+3*s.original[1]];
 if(s.mapId!==15||map.events.length!==s.eventId||s.position.join()!==expected.join()||map.data[(5*map.height+s.position[1])*map.width+s.position[0]]!==4||map.events.some(e=>e&&e.x===s.position[0]&&e.y===s.position[1]))throw Error('Stonekeep TEXT1 source projection/event/piso conflict');
 const conditions={actorId:1,actorValid:false,itemId:1,itemValid:false,selfSwitchCh:'A',selfSwitchValid:false,switch1Id:1,switch1Valid:false,switch2Id:1,switch2Valid:false,variableId:1,variableValid:false,variableValue:0};
 const page={conditions,image:{tileId:0,characterName:'',characterIndex:0,direction:2,pattern:1},moveType:0,moveRoute:{list:[{code:0,parameters:[]}],repeat:false,skippable:false,wait:false},moveSpeed:3,moveFrequency:3,walkAnime:false,stepAnime:false,directionFix:true,through:true,priorityType:0,trigger:1,list:[{code:123,indent:0,parameters:['A',0]},{code:101,indent:0,parameters:['',0,0,2]},...s.text.map(line=>({code:401,indent:0,parameters:[line]})),{code:0,indent:0,parameters:[]}]};
 const done=JSON.parse(JSON.stringify(page));done.conditions.selfSwitchValid=true;done.trigger=0;done.list=[{code:0,indent:0,parameters:[]}];
 map.events.push({id:s.eventId,name:'Stonekeep · TEXT1 · umidade',note:'StonekeepAmbient:'+s.id,x:s.position[0],y:s.position[1],pages:[page,done]});
 config.environmentTexts=[{id:s.id,eventId:s.eventId,original:s.original,position:s.position,textIndex:1,soundIndex:255,activation:'playerTouchOnceSelfSwitchA'}];
 // TEXT0 is intentionally a separate native page: no persistent read switch.
 const t=JSON.parse(fs.readFileSync(path.join(__dirname,'../doc/mapas/STONEKEEP_TEXT0_M02.json'),'utf8'));
 const target=[3+3*(89-t.original[0]),3+3*t.original[1]];
 if(t.mapId!==15||map.events.length!==t.eventId||t.position.join()!==target.join()||map.data[(5*map.height+t.position[1])*map.width+t.position[0]]!==4||map.events.some(e=>e&&e.x===t.position[0]&&e.y===t.position[1]))throw Error('Stonekeep TEXT0 source projection/event/piso conflict');
 const label=JSON.parse(JSON.stringify(page));
 label.list=[{code:101,indent:0,parameters:['',0,0,2]},...t.text.map(line=>({code:401,indent:0,parameters:[line]})),{code:0,indent:0,parameters:[]}];
 map.events.push({id:t.eventId,name:'Stonekeep · TEXT0 · As prisões',note:'StonekeepAmbient:'+t.id,x:t.position[0],y:t.position[1],pages:[label]});
 config.environmentTexts.push({id:t.id,eventId:t.eventId,original:t.original,position:t.position,textIndex:0,soundIndex:255,activation:'playerTouchEveryEntry'});
 // Only this approved TEXT2 reference; independent of nearby treasure receipts.
 const u=JSON.parse(fs.readFileSync(path.join(__dirname,'../doc/mapas/STONEKEEP_TEXT2_M02.json'),'utf8'));
 const projected=[3+3*(89-u.original[0]),3+3*u.original[1]];
 if(u.mapId!==15||map.events.length!==u.eventId||u.position.join()!==projected.join()||map.data[(5*map.height+u.position[1])*map.width+u.position[0]]!==4||map.events.some(e=>e&&e.x===u.position[0]&&e.y===u.position[1]))throw Error('Stonekeep TEXT2 source projection/event/piso conflict');
 const description=JSON.parse(JSON.stringify(label));
 description.list=[{code:101,indent:0,parameters:['',0,0,2]},...u.text.map(line=>({code:401,indent:0,parameters:[line]})),{code:0,indent:0,parameters:[]}];
 map.events.push({id:u.eventId,name:'Stonekeep · TEXT2 · baú mofado',note:'StonekeepAmbient:'+u.id,x:u.position[0],y:u.position[1],pages:[description]});
 config.environmentTexts.push({id:u.id,eventId:u.eventId,original:u.original,position:u.position,textIndex:2,soundIndex:255,activation:'playerTouchEveryEntry'});
 const v=JSON.parse(fs.readFileSync(path.join(__dirname,'../doc/mapas/STONEKEEP_TEXT3_M02.json'),'utf8'));
 const target3=[3+3*(89-v.original[0]),3+3*v.original[1]];
 if(v.mapId!==15||map.events.length!==v.eventId||v.position.join()!==target3.join()||map.data[(5*map.height+v.position[1])*map.width+v.position[0]]!==4||map.events.some(e=>e&&e.x===v.position[0]&&e.y===v.position[1]))throw Error('Stonekeep TEXT3 source projection/event/piso conflict');
 const room=JSON.parse(JSON.stringify(label));
 room.list=[{code:101,indent:0,parameters:['',0,0,2]},...v.text.map(line=>({code:401,indent:0,parameters:[line]})),{code:0,indent:0,parameters:[]}];
 map.events.push({id:v.eventId,name:'Stonekeep · TEXT3 · antigos escritórios',note:'StonekeepAmbient:'+v.id,x:v.position[0],y:v.position[1],pages:[room]});
 config.environmentTexts.push({id:v.id,eventId:v.eventId,original:v.original,position:v.position,textIndex:3,soundIndex:255,activation:'playerTouchEveryEntry'});
 const w=JSON.parse(fs.readFileSync(path.join(__dirname,'../doc/mapas/STONEKEEP_TEXT4_M02.json'),'utf8'));
 const target4=[3+3*(89-w.original[0]),3+3*w.original[1]];
 if(w.mapId!==15||map.events.length!==w.eventId||w.position.join()!==target4.join()||map.data[(5*map.height+w.position[1])*map.width+w.position[0]]!==4||map.events.some(e=>e&&e.x===w.position[0]&&e.y===w.position[1]))throw Error('Stonekeep TEXT4 source projection/event/piso conflict');
 const notice=JSON.parse(JSON.stringify(label));
 notice.list=[{code:101,indent:0,parameters:['',0,0,2]},...w.text.map(line=>({code:401,indent:0,parameters:[line]})),{code:0,indent:0,parameters:[]}];
 map.events.push({id:w.eventId,name:'Stonekeep · TEXT4 · aviso dos sobreviventes',note:'StonekeepAmbient:'+w.id,x:w.position[0],y:w.position[1],pages:[notice]});
 config.environmentTexts.push({id:w.id,eventId:w.eventId,original:w.original,position:w.position,textIndex:4,soundIndex:255,activation:'playerTouchEveryEntry'});
};
