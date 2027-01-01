#!/usr/bin/env node
'use strict';
// Focal read-only TEXT2 query. Git blobs are data, never imported/executed.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {GitReader,projectStonekeep,sha}=require('./verify-delivery.cjs');
function inspect(root,ref,cacheRoot,original=[63,70],state='planned'){
 assert(['planned','integrated'].includes(state),'Invalid state');
 const r=new GitReader(root),commit=r.resolve(ref),read=p=>JSON.parse(r.read(commit,p));
 const provenance=read('doc/mapas/STONEKEEP_TEXT1_M02.json');
 const cp=path.join(cacheRoot,'m02-objects/39699021.MIF-1.json'),ip=path.join(cacheRoot,'m02-objects/STKEEP1.INF');
 const cb=fs.readFileSync(cp),ib=fs.readFileSync(ip);
 assert.equal(sha(cb),provenance.cacheSha256);assert.equal(sha(ib),provenance.decodedInfSha256);
 const cache=JSON.parse(cb),inf=ib.toString('latin1');
 const block=inf.match(/\*TEXT 2\s+([\s\S]*?)(?=\*TEXT 3)/);assert(block);
 const text=block[1].trim().replace(/\s+/g,' ');
 assert.equal(text,'The chest is moldy, as if it had been submerged in water before being brought here.');
 assert(/\*ITEM 7\s+chestc\.img/i.test(inf));assert(/\*ITEM 8\s+chesto\.img/i.test(inf));
 const triggers=[];for(let i=0;i<cache.level.TRIG.length;i+=4)triggers.push(cache.level.TRIG.slice(i,i+4));
 const refs=triggers.filter(t=>t[2]===2);assert.deepEqual(refs,[[63,70,2,255],[62,71,2,255],[35,62,2,255],[36,62,2,255]]);
 assert(refs.some(t=>t[0]===original[0]&&t[1]===original[1]),'Coordinate is not a confirmed TEXT2 reference');
 const indexed=read('doc/evidencias/stonekeep-revisao-residual/revisao.json').triggers.filter(t=>t.textIndex===2);
 assert.equal(indexed.length,refs.length);
 refs.forEach(t=>{const found=indexed.filter(v=>v.original.join()===t.slice(0,2).join());assert.equal(found.length,1);assert.deepEqual(found[0].map015,projectStonekeep(t));assert.equal(found[0].soundIndex,t[3]);});
 const projected=projectStonekeep(original),map=read('data/Map015.json'),whole=read('data/ArenaStonekeepWhole.json');
 assert(whole.coordinates.original.includes('wholeX=3+3*(89-originalX)'));
 const inventory=read('doc/evidencias/m02-stonekeep-cobertura/inventario.json');
 const sourceAt=original[1]*cache.width+original[0];
 const nearbySources=inventory.optionalSources.filter(s=>Math.abs(s.original[0]-original[0])<=2&&Math.abs(s.original[1]-original[1])<=2).map(s=>{
  const candidates=whole.treasures.filter(t=>t.sourceOriginal.join()===s.original.join());assert.equal(candidates.length,1);
  const t=candidates[0],e=map.events[t.eventId],xy=projectStonekeep(s.original);assert.deepEqual([t.x,t.y],xy);assert.deepEqual([e.x,e.y],xy);assert.equal(e.note,t.id);assert.equal(t.sourceFlat,s.resource);
  const at=s.original[1]*cache.width+s.original[0];assert.equal(cache.level.MAP1[at],0x8000|s.flat);
  return {original:s.original,resource:s.resource,flat:s.flat,map1:cache.level.MAP1[at],projected:xy,logicalId:t.id,eventId:t.eventId,pages:e.pages.map(p=>({trigger:p.trigger,priority:p.priorityType,through:p.through,conditions:p.conditions,commands:p.list}))};
 });
 const nearbyEvents=map.events.filter(e=>e&&Math.abs(e.x-projected[0])<=3&&Math.abs(e.y-projected[1])<=3).map(e=>({id:e.id,position:[e.x,e.y],note:e.note}));
 const neighborhood=[];for(let y=projected[1]-1;y<=projected[1]+1;y++)for(let x=projected[0]-1;x<=projected[0]+1;x++)neighborhood.push({position:[x,y],region:map.data[(5*map.height+y)*map.width+x]});
 const paths=r.paths(commit).filter(p=>p.startsWith('data/')&&p.endsWith('.json')||p.startsWith('js/')&&p.endsWith('.js'));
 const topic=/moldy|mold and decay|mofo|bolor|mofad|submer|brought here|trazid[oa] para c[aá]/i,exact=[],topicHits=[],chestHits=[];
 let strings=0;
 const record=(p,location,s)=>{strings++;const normalized=s.replace(/\s+/g,' ').trim();if(normalized===text)exact.push({path:p,location,text:s});if(topic.test(s))topicHits.push({path:p,location,text:s});if(/ba[uú]|chest/i.test(s)&&/Stonekeep|Quests|Dialog|Journal/.test(p))chestHits.push({path:p,location,text:s});};
 function walk(p,v,ptr=''){if(typeof v==='string')record(p,ptr,v);else if(v&&typeof v==='object')for(const [k,w]of Object.entries(v))walk(p,w,ptr+'/'+k.replace(/~/g,'~0').replace(/\//g,'~1'));}
 for(const p of paths){const s=r.read(commit,p).toString('utf8');if(p.endsWith('.json'))walk(p,JSON.parse(s));else s.split('\n').forEach((line,i)=>record(p,'line '+(i+1),line));}
 const atSource=map.events.filter(e=>e&&e.x===projected[0]&&e.y===projected[1]).map(e=>({id:e.id,note:e.note}));
 const registered=(whole.environmentTexts||[]).filter(t=>t.textIndex===2);
 if(state==='planned'){assert.equal(atSource.length,0);assert.equal(registered.length,0);}
 else {
  assert.deepEqual(original,[63,70],'Only the approved TEXT2 reference is integrated');
  const spec=read('doc/mapas/STONEKEEP_TEXT2_M02.json'),e=map.events[976],p=e.pages[0];assert.equal(spec.eventId,976);assert.deepEqual(spec.original,original);assert.deepEqual(spec.position,projected);assert.equal(spec.originalText,text);
  assert.equal(atSource.length,1);assert.equal(registered.length,1);assert.equal(registered[0].eventId,976);assert.deepEqual(registered[0].original,original);assert.deepEqual(registered[0].position,projected);assert.equal(registered[0].activation,'playerTouchEveryEntry');assert.equal(e.note,'StonekeepAmbient:'+spec.id);assert.equal(e.pages.length,1);assert.equal(p.trigger,1);assert.equal(p.priorityType,0);assert.equal(p.through,true);assert.equal(p.image.characterName,'');assert(!Object.entries(p.conditions).some(([k,v])=>k.endsWith('Valid')&&v));
  assert.equal(spec.text.join(' '),'O baú está mofado, como se tivesse sido submerso antes de ser trazido para cá.');assert.deepEqual(p.list,[{code:101,indent:0,parameters:['',0,0,2]},...spec.text.map(t=>({code:401,indent:0,parameters:[t]})),{code:0,indent:0,parameters:[]}]);
  for(const t of refs.slice(1)){const xy=projectStonekeep(t);assert(!map.events.some(e=>e&&e.note===('StonekeepAmbient:stonekeep.ambient.text2.mif'+t[0]+'.'+t[1])));assert(!registered.some(v=>v.position.join()===xy.join()));}
 }
 return {status:'technical_pass',state,commit,source:{originalMifSha256Inherited:provenance.originalMifSha256,cache:{path:cp,sha256:sha(cb)},inf:{path:ip,sha256:sha(ib)},textIndex:2,text,allReferences:refs,selected:original,trigger:refs.find(t=>t[0]===original[0]&&t[1]===original[1]),triggerOrdinalZeroBased:triggers.findIndex(t=>t[0]===original[0]&&t[1]===original[1]&&t[2]===2),itemDeclarations:{7:'CHESTC.IMG',8:'CHESTO.IMG'},map1:cache.level.MAP1[sourceAt],flor:cache.level.FLOR[sourceAt]},projected,atSource,registered,neighborhood,nearbySources,nearbyEvents,currentTexts:whole.environmentTexts,search:{paths,files:paths.length,stringsOrLines:strings,exact,topicPattern:topic.source,topicHits,chestHits,limits:'Lexical candidate selection only. Human review of consumer purpose/conditions is required; no universal semantic-absence proof.'},limits:['No original execution, extraction, browser, saves, generation or network','MIF hash inherited; existing cache/decoded INF bytes rehashed','TRIG and nearby chest coordinates do not establish causal binding, original activation, frequency or persistence','No production function loaded or executed; technical_pass certifies this static query, not implementation or manual acceptance']};
}
if(require.main===module){try{const o={};for(let i=2;i<process.argv.length;i++){const k=process.argv[i];if(k==='--json'){assert(!o[k]);o[k]=true;}else {assert(['--root','--ref','--cache-root','--original','--state'].includes(k)&&!o[k]);o[k]=process.argv[++i];assert(o[k]);}}
 assert(o['--cache-root'],'Explicit --cache-root required');const xy=(o['--original']||'63,70').split(',').map(Number);assert(xy.length===2&&xy.every(v=>Number.isInteger(v)&&v>=0&&v<90));const result=inspect(o['--root']||'.',o['--ref']||'HEAD',o['--cache-root'],xy,o['--state']||'planned');console.log(o['--json']?JSON.stringify(result,null,2):`${result.status}: TEXT2 MIF(${xy}) -> Map015(${result.projected}); state=${result.state}; references=${result.source.allReferences.length}; sourcesNearby=${result.nearbySources.length}; exactTextHits=${result.search.exact.length}; scanned=${result.search.files}; static query only`);
 }catch(e){console.error(e.message);process.exitCode=1;}}
module.exports={inspect};
