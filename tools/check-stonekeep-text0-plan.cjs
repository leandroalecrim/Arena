#!/usr/bin/env node
'use strict';
// Read-only TEXT0 planning evidence. No generation, runtime execution or save access.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const {GitReader}=require('./verify-delivery.cjs');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function inspect(root,ref,cacheRoot,state='planned'){
 assert(['planned','integrated'].includes(state),'Unknown state');
 const r=new GitReader(root),commit=r.resolve(ref),read=p=>JSON.parse(r.read(commit,p));
 const cachePath=path.join(cacheRoot,'m02-objects/39699021.MIF-1.json'),infPath=path.join(cacheRoot,'m02-objects/STKEEP1.INF');
 const raw=fs.readFileSync(cachePath),infRaw=fs.readFileSync(infPath),cached=JSON.parse(raw),inf=infRaw.toString('latin1');
 const provenance=read('doc/mapas/STONEKEEP_TEXT1_M02.json');
 // TEXT1 supplies only the identity of the shared cache, never TEXT0 behavior.
 assert.equal(sha(raw),provenance.cacheSha256);assert.equal(sha(infRaw),provenance.decodedInfSha256);
 const triggers=[];for(let i=0;i<cached.level.TRIG.length;i+=4)triggers.push(cached.level.TRIG.slice(i,i+4));
 const found=triggers.filter(x=>x[2]===0);assert.deepEqual(found,[[30,42,0,255]]);
 const text=inf.split('*TEXT 0')[1].split('*TEXT 1')[0].trim().replace(/\s+/g,' ');assert.equal(text,'The Prisons');
 const indexed=read('doc/evidencias/stonekeep-revisao-residual/revisao.json').triggers.filter(t=>t.textIndex===0);
 assert.equal(indexed.length,1);assert.deepEqual(indexed[0].original,[30,42]);
 const projected=[3+3*(89-30),3+3*42];assert.deepEqual(projected,indexed[0].map015);
 const map=read('data/Map015.json'),whole=read('data/ArenaStonekeepWhole.json'),eventsAtSource=map.events.filter(e=>e&&e.x===projected[0]&&e.y===projected[1]).map(e=>({id:e.id,note:e.note}));
 const neighborhood=[];for(let y=projected[1]-1;y<=projected[1]+1;y++)for(let x=projected[0]-1;x<=projected[0]+1;x++)neighborhood.push({position:[x,y],region:map.data[(5*map.height+y)*map.width+x]});
 const commands=map.events.filter(Boolean).flatMap(e=>e.pages.flatMap(p=>p.list.filter(c=>c.code===401||c.code===405).flatMap(c=>c.parameters.filter(v=>typeof v==='string').map(text=>({eventId:e.id,text})))));
 const labels=commands.filter(x=>/^(the prisons|as prisões)$/i.test(x.text.trim()));
 const currentTexts=whole.environmentTexts||[],alreadyRegistered=currentTexts.filter(t=>t.textIndex===0||t.original&&t.original.join()===['30','42'].join());
 const nearbyDoors=whole.doors.filter(d=>Math.abs(d.center[0]-projected[0])+Math.abs(d.center[1]-projected[1])<=5);
 // Native flag order, as in the existing delivery verifier's floor inspection.
 const flags=read('data/Tilesets.json')[map.tilesetId].flags;
 function tilePass(x,y,d){const bit=1<<(d/2-1);for(let z=3;z>=0;z--){const tile=map.data[(z*map.height+y)*map.width+x],f=flags[tile];if(f===undefined)return false;if(f&16)continue;return !(f&bit);}return false;}
 const staticApproaches=[2,4,6,8].map(d=>{const dx=d===6?1:d===4?-1:0,dy=d===2?1:d===8?-1:0,x=projected[0]-dx,y=projected[1]-dy;return {direction:d,from:[x,y],to:projected,flagsAllow:tilePass(x,y,d)&&tilePass(...projected,10-d)};});
 if(state==='planned'){assert.equal(eventsAtSource.length,0);assert.equal(labels.length,0);assert.equal(alreadyRegistered.length,0);}
 else {
  const source=read('doc/mapas/STONEKEEP_TEXT0_M02.json');
  assert.equal(eventsAtSource.length,1);assert.equal(labels.length,1);assert.equal(alreadyRegistered.length,1);
  const bound=alreadyRegistered[0],event=map.events[source.eventId];
  assert.equal(source.eventId,975);assert.equal(bound.eventId,975);assert.deepEqual(bound.original,[30,42]);assert.deepEqual(bound.position,projected);assert.equal(bound.activation,'playerTouchEveryEntry');
  assert.equal(event.note,'StonekeepAmbient:'+source.id);assert.deepEqual([event.x,event.y],projected);assert.equal(event.pages.length,1);
  const page=event.pages[0];assert.equal(page.priorityType,0);assert.equal(page.through,true);assert.equal(page.trigger,1);assert.equal(page.image.characterName,'');
  assert(!Object.entries(page.conditions).some(([k,v])=>k.endsWith('Valid')&&v));
  assert.deepEqual(page.list,[{code:101,indent:0,parameters:['',0,0,2]},{code:401,indent:0,parameters:['As prisões']},{code:0,indent:0,parameters:[]}]);
 }
 const at=42*cached.width+30;assert.equal(cached.level.MAP1[at],0);assert.equal(neighborhood.find(n=>n.position.join()===projected.join()).region,4);
 return {status:'technical_pass',state,commit,source:{mif:provenance.originalMifSha256,cachePath,cacheSha256:sha(raw),infPath,infSha256:sha(infRaw),trigger:found[0],text,map1:cached.level.MAP1[at],flor:cached.level.FLOR[at]},projected,eventsAtSource,exactEquivalentLabels:labels,alreadyRegistered,neighborhood,staticApproaches,nearbyDoors:nearbyDoors.map(d=>({id:d.id,sourceOriginal:d.sourceOriginal,center:d.center,footprint:d.footprint,lockValue:d.lockValue})),currentTexts,limits:['Static cache/inventory/config/map cross-check only; no original or browser execution',state==='planned'?'No exact nominal equivalent found; not a universal semantic-duplication proof':'Exactly one registered/native-page binding; dynamic entry/load behavior must be tested in browser','Flag inspection is not executed movement, pathfinding or dynamic-door validation','No behavior inferred from TEXT1 or image appearance; integrated mode checks the explicit TEXT0 contract','Read-only query: no content generated']};
}
if(require.main===module){try{let root='.',ref='HEAD',cacheRoot,state='planned',json=false;const a=process.argv.slice(2);for(let i=0;i<a.length;i++){if(a[i]==='--json')json=true;else if(['--root','--ref','--cache-root','--state'].includes(a[i])){const k=a[i],v=a[++i];if(!v)throw Error('Missing argument');if(k==='--root')root=v;else if(k==='--ref')ref=v;else if(k==='--state')state=v;else cacheRoot=v;}else throw Error('Unknown argument');}if(!cacheRoot)throw Error('Explicit --cache-root required');const result=inspect(root,ref,cacheRoot,state);console.log(json?JSON.stringify(result,null,2):`${result.status}: TEXT0 MIF(30,42) -> Map015(${result.projected}); state=${state}; static evidence only`);}catch(e){console.error(e.message);process.exitCode=1;}}
module.exports={inspect};
