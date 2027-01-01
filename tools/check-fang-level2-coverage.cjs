#!/usr/bin/env node
'use strict';
// Explicit read-only audit of existing source caches and committed project data.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {GitReader}=require('./verify-delivery.cjs');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function audit(x){
 const issues=[],check=(v,m)=>{if(!v)issues.push(m);},key=p=>p.join(',');
 const level=x.plan.levels.find(l=>l.level===2),area=x.campaign.areas.find(a=>a.id==='fang-lair.lower');
 const entries=area.encounters.entries, flatText=x.inf.split('@FLATS NOSHOW')[1]?.split('@')[0];
 if(!flatText)throw Error('Missing original INF flat section');
 const flats=[];let item=null;
 for(const raw of flatText.split(/\r?\n/)){const line=raw.trim();if(!line)continue;
  if(line.startsWith('*')){const m=/^\*ITEM\s+(\d+)/i.exec(line);if(m)item=+m[1];continue;}
  flats.push({resource:line.split(/\s/)[0].toUpperCase(),item});item=null;
 }
 const species={34:[3,3],38:[4,5],41:[5,6],42:[10,11]}, original=[];
 x.cache.level.MAP1.forEach((v,i)=>{if((v&0xff00)!==0x8000)return;const flat=v&255,f=flats[flat];
  if(f&&f.item>=32&&f.item<=55)original.push({original:[i%x.cache.width,Math.floor(i/x.cache.width)],flat,...f});
 });
 for(const [name,rows,get] of [['source',original,r=>key(r.original)],['matrix',level.encounters,r=>key(r.original)],['config-position',entries,r=>key(r.sourceOriginal)],['config-id',entries,r=>r.id],['config-event',entries,r=>r.eventId]]){
  const values=rows.map(get);check(new Set(values).size===values.length,'duplicate '+name);
 }
 const rows=[];
 for(const src of original){
  const k=key(src.original),before=issues.length,planned=level.encounters.filter(e=>key(e.original)===k),configured=entries.filter(e=>key(e.sourceOriginal)===k);
  check(planned.length===1,'matrix absent/duplicated '+k);check(configured.length===1,'config absent/duplicated '+k);
  const p=planned[0],e=configured[0];if(!p||!e)continue;
  check(p.flat===src.flat&&p.item===src.item&&p.resource===src.resource,'source identity mismatch '+k);
  check(p.status!=='pending','matrix still pending '+k);
  const expected=[3+3*(level.crop[1]-src.original[0]),3+3*(src.original[1]-level.crop[2])];
  const pair=species[src.item];check(!!pair,'unsupported original species '+k);
  if(pair)check(e.enemyId===pair[0]&&e.troopId===pair[1],'species/troop substituted '+k);
  check(key(e.origin)===key(expected),'projection mismatch '+k);
  check(p.eventId===undefined||p.eventId===e.eventId,'planned event mismatch '+k);
  check(p.id===undefined||p.id===e.id,'planned encounter id mismatch '+k);
  check(e.sourceFlat===`FANG2 flat${src.flat} ${src.resource} / ITEM${src.item}`,'source link mismatch '+k);
  const ev=x.map.events[e.eventId];check(!!ev,'generated event absent '+k);
  if(ev){check(ev.id===e.eventId&&key([ev.x,ev.y])===key(expected),'event position/id mismatch '+k);
   check(ev.note==='ArenaEncounter:'+e.id,'generated note mismatch '+k);
   check(ev.pages.length===1,'unexpected event pages '+k);
   const page=ev.pages[0],list=page.list;
   check(list.length===2&&list[0].code===355&&list[0].parameters[0]===`ArenaEncounters.start(${JSON.stringify(e.id)});`&&list[1].code===0,'encounter command mismatch '+k);
   check(page.trigger===2&&page.priorityType===1&&!page.through,'encounter page contract '+k);
   check(!Object.keys(page.conditions).filter(k=>k.endsWith('Valid')).some(k=>page.conditions[k]),'unexpected conditional gate '+k);
  }
  const enemy=x.enemies[e.enemyId],troop=x.troops[e.troopId],visual=area.encounters.mapVisuals[e.enemyId],motion=x.motion.enemies[e.enemyId];
  check(!!enemy&&!!troop&&troop.members.length===1&&troop.members[0].enemyId===e.enemyId&&!troop.members[0].hidden,'enemy/troop absent or substituted '+k);
  check(!!enemy?.actions.length&&enemy.actions.every(a=>!!x.skills[a.skillId]),'skill reference missing '+k);
  check(!!visual&&x.paths.has('img/characters/'+visual.file+'.png'),'walk asset reference missing '+k);
  check(!!motion&&x.paths.has('img/enemies/'+motion.file+'.png'),'battle asset reference missing '+k);
  check(e.questSpecific===true&&e.regions.includes(4),'encounter configuration mismatch '+k);
  const idx=(5*x.map.height+expected[1])*x.map.width+expected[0];check(x.map.data[idx]===4,'contact origin not dry region4 '+k);
  rows.push({...src,projected:expected,eventId:e.eventId,id:e.id,enemyId:e.enemyId,troopId:e.troopId,actions:enemy?.actions.map(a=>a.skillId),walk:visual?.file,battle:motion?.file,status:issues.length===before?'matched':'failed'});
 }
 const sourceKeys=new Set(original.map(r=>key(r.original)));
 for(const p of level.encounters)check(sourceKeys.has(key(p.original)),'unexpected matrix position '+key(p.original));
 for(const e of entries)check(sourceKeys.has(key(e.sourceOriginal)),'unexpected config position '+key(e.sourceOriginal));
 const mapEncounters=x.map.events.filter(e=>e&&e.note.startsWith('ArenaEncounter:'));
 check(mapEncounters.length===entries.length,'unexpected/absent generated encounter events');
 for(const e of mapEncounters)check(entries.some(c=>c.eventId===e.id&&e.note==='ArenaEncounter:'+c.id),'unexpected generated encounter '+e.id);
 check(original.length===19&&entries.length===19&&level.encounters.length===19,'19-source-record scope mismatch');
 return {status:issues.length?'failed':'technical_pass',counts:{source:original.length,matrix:level.encounters.length,configuration:entries.length,generated:mapEncounters.length},bySpecies:original.reduce((a,r)=>(a[r.resource]=(a[r.resource]||0)+1,a),{}),issues,rows};
}
function load(root,ref,cacheRoot){
 const r=new GitReader(root),commit=r.resolve(ref),read=p=>JSON.parse(r.read(commit,p));
 const cachePath=path.join(cacheRoot,'m02-objects/42068779.MIF-2.json'),infPath=path.join(cacheRoot,'m02-objects/FANG2.INF');
 const cacheRaw=fs.readFileSync(cachePath),infRaw=fs.readFileSync(infPath),cache=JSON.parse(cacheRaw),proof=read('doc/evidencias/fang-ramo-seco-norte/fonte.json');
 const layers={};for(const tag of ['MAP1','FLOR']){const vals=cache.level[tag],b=Buffer.alloc(vals.length*2);vals.forEach((v,i)=>b.writeUInt16LE(v,i*2));layers[tag]=sha(b);if(layers[tag]!==proof.layers[tag])throw Error('Cache layer hash differs from existing source verification: '+tag);}
 if(cache.level.INFO!=='FANG2.INF'||sha(infRaw)!==proof.inf.decodedCacheSha256)throw Error('INF cache provenance mismatch');
 const x={plan:read('doc/mapas/FANG_COBERTURA_M02.json'),campaign:read('data/ArenaCampaign.json'),map:read('data/Map017.json'),enemies:read('data/Enemies.json'),troops:read('data/Troops.json'),skills:read('data/Skills.json'),motion:read('data/ArenaBattleMotion.json'),paths:new Set(r.paths(commit)),cache,inf:infRaw.toString('latin1')};
 if(cache.width!==100||cache.height!==100||x.plan.sha256!==proof.mifSha256)throw Error('Source dimensions/hash provenance mismatch');
 return {x,provenance:{commit,originalFile:x.plan.source,originalSha256:x.plan.sha256,cachePath,cacheSha256:sha(cacheRaw),infPath,infSha256:sha(infRaw),layers,priorLayerVerification:'doc/evidencias/fang-ramo-seco-norte/fonte.json',scope:'Reused source cache; no new original extraction or DOS execution'}};
}
if(require.main===module){try{
 let root='.',ref='HEAD',cacheRoot,json=false;const a=process.argv.slice(2);
 for(let i=0;i<a.length;i++){if(a[i]==='--json')json=true;else if(['--root','--ref','--cache-root'].includes(a[i])){const k=a[i],v=a[++i];if(!v)throw Error('Missing argument');if(k==='--root')root=v;else if(k==='--ref')ref=v;else cacheRoot=v;}else throw Error('Unknown argument');}
 if(!cacheRoot)throw Error('Explicit --cache-root required; existing reference cache only');
 const {x,provenance}=load(root,ref,cacheRoot),result={...audit(x),provenance,limits:['Static links and cached original records only; no movement, access graph, combat, hydration, save or manual test executed.','Generated event image is a template; runtime visual is selected from mapVisuals by enemyId.','19 excludes scripted retaliation, treasures, random encounters and full geometry coverage.']};
 console.log(json?JSON.stringify(result,null,2):`${result.status}: ${result.counts.source} original / ${result.counts.configuration} configured / ${result.counts.generated} generated; ${result.issues.length} divergences`);process.exitCode=result.status==='technical_pass'?0:1;
 }catch(e){console.error('invalid_input: '+e.message);process.exitCode=2;}}
module.exports={audit,load};
