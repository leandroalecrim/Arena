// Controlled RAM fixtures, own ephemeral server/profile. Not personal or historical saves.
const fs=require('fs'),path=require('path'),http=require('http'),cp=require('child_process'),assert=require('assert/strict');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const R=path.resolve(__dirname,'..'),BASE=process.env.ARENA_TEST_BASE||'2fca833fffcb0307e1255501bbfe9fe36c6330cc',OUT=path.join(R,'doc/evidencias/hammerfell39-mage-integracao/funcional');
const read=f=>JSON.parse(fs.readFileSync(path.join(R,f),'utf8')),old=f=>JSON.parse(cp.execFileSync('git',['show',BASE+':'+f],{cwd:R,encoding:'utf8',maxBuffer:30e6})),checks=[];
const config=read('data/ArenaHammerfellDungeon39.json'),mage=config.encounters.entries.find(e=>e.enemyId===19),prior=old('data/ArenaHammerfellDungeon39.json');
assert.equal(mage.id,'hammerfell39.sample.8.1');assert.deepEqual(mage.sourceOriginal,[59,28]);assert.deepEqual(mage.origin,[15,87]);
assert.deepEqual(config.encounters.entries.slice(0,8),prior.encounters.entries);
for(const k of ['doors','props','pending','treasures','restPoints'])assert.deepEqual(config[k],prior[k]);
assert.deepEqual(config.sample.rolls.map(({status,...r})=>r),prior.sample.rolls.map(({status,...r})=>r));
assert.equal(config.sample.rolls.filter(r=>r.status==='pendente de asset').length,5);
for(const [name,id]of[['Enemies',19],['Troops',20]])assert.deepEqual(read('data/'+name+'.json').slice(0,id),old('data/'+name+'.json'));
for(const name of ['ArenaBattle','ArenaBattleMotion','ArenaLoot','ArenaPursuit','ArenaBattleUI']){
 const now=read('data/'+name+'.json');delete(name==='ArenaPursuit'?now.species:name==='ArenaBattleUI'?now.contactFormation.extents:now.enemies)['19'];assert.deepEqual(now,old('data/'+name+'.json'),name+' previous records unchanged');
}
const generated=['img/enemies/Arena_Combat_mage_v01.png','img/characters/$Arena_mage_walk_v01.png','doc/arte/mage-v01/runtime-exports.json','data/Enemies.json','data/Troops.json','data/ArenaBattle.json','data/ArenaBattleMotion.json','data/ArenaBattleUI.json','data/ArenaLoot.json','data/ArenaPursuit.json','data/Map026.json','data/ArenaHammerfellDungeon39.json'];
const bytes=f=>{const b=fs.readFileSync(path.join(R,f));return f.endsWith('.json')?b.toString('utf8').replace(/\r/g,''):b;},frozen=generated.map(bytes);
for(let k=0;k<2;k++){
 cp.execFileSync(process.env.ARENA_PYTHON||'python',['tools/build-mage-runtime.py'],{cwd:R});cp.execFileSync(process.env.ARENA_PYTHON||'python',['tools/build-contact-formation-bounds.py'],{cwd:R});cp.execFileSync(process.execPath,['tools/build-hammerfell-dungeon39.cjs'],{cwd:R});
 generated.forEach((f,i)=>assert.deepEqual(bytes(f),frozen[i],f+' rebuild '+k));
}
checks.push('duas reconstruções estáveis; oito eventos/IDs anteriores, sorteios, portas, geometria e cadastros anteriores preservados');
const server=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(new URL(q.url,'http://x').pathname).replace(/\/$/,'/index.html'));if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}r.setHeader('Content-Type',({'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.css':'text/css','.ttf':'font/ttf','.ogg':'audio/ogg','.m4a':'audio/mp4'})[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r);});
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});await new Promise(ok=>server.listen(0,'127.0.0.1',ok));const browser=await chromium.launch({channel:'chrome',headless:true}),context=await browser.newContext({viewport:{width:1100,height:850}}),p=await context.newPage(),errors=[],missing=[];
 p.setDefaultTimeout(30000);p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400&&!r.url().includes('__arena_dev')&&!r.url().endsWith('favicon.ico'))missing.push(r.url());});
 const frames=n=>p.evaluate(n=>new Promise(ok=>{let last=Graphics.frameCount;(function f(){if(Graphics.frameCount!==last){last=Graphics.frameCount;n--;}n>0?requestAnimationFrame(f):ok();})();}),n);
 const ready=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gameMap.mapId()===26&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove()&&ImageManager.isReady());
 const title=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow?.isOpenAndActive());
 const battle=async()=>{for(let i=0;i<180;i++){if(await p.evaluate(()=>SceneManager._scene instanceof Scene_Battle&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&ImageManager.isReady()&&BattleManager._phase==='input'&&!$gameMessage.isBusy()))return;if(await p.evaluate(()=>SceneManager._scene instanceof Scene_Battle&&$gameMessage.isBusy()))await key('Enter');await frames(6);}throw Error('battle did not reach input');};
 const key=async k=>{await p.keyboard.down(k);await frames(3);await p.keyboard.up(k);await frames(3);};
 const storage=()=>p.evaluate(()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage[k]])));
 async function enter(){assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.start()),true);await ready();await p.evaluate(()=>{$gameTemp._arenaEncounterLock={id:'fixture'};$arenaHammerfellDungeon39.encounters.entries.forEach(v=>$gameMap.event(v.eventId)._locked=true);});}
 async function contact(group=false){
  assert.equal(await p.evaluate(({id,group})=>{const c=$arenaHammerfellDungeon39,e=c.encounters.entries.find(v=>v.id===id),m=$gameMap.event(e.eventId);m.locate(15,87);m._locked=true;$gamePlayer.locate(15,88);$gamePlayer.center(15,88);$gamePlayer.setDirection(8);
   if(group){const g=c.encounters.entries.find(v=>v.enemyId===2),rat=c.encounters.entries.find(v=>v.enemyId===1);$gameMap.event(g.eventId).locate(16,88);$gameMap.event(rat.eventId).locate(14,88);[g,rat].forEach(v=>$gameMap.event(v.eventId)._arenaPursuitMode='chase');}
   $gameTemp._arenaEncounterLock=null;const ok=ArenaEncounters.start(id,'player');if(group){c.encounters.entries.filter(v=>[1,2].includes(v.enemyId)).filter((v,i,a)=>i===a.findIndex(x=>x.enemyId===v.enemyId)).forEach(v=>{if(!ArenaEncounters.start(v.id,'enemy'))throw Error('group contact invalid');});}return ok;},{id:mage.id,group}),true);
  await battle();assert.equal(await p.evaluate(()=>ArenaEncounters.start('hammerfell39.sample.8.1','player')),false);
 }
 async function returnMap(){for(let i=0;i<100&&await p.evaluate(()=>!(SceneManager._scene instanceof Scene_Map));i++){await key('Enter');await frames(8);}await ready();}
 try{
  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();const stored=await storage();await enter();
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()&&!$gameSystem.isSaveEnabled()&&!DataManager.saveGame(1)),true);
  // Real native walking; pause autonomous decisions only in this controlled fixture.
  await p.evaluate(()=>{window.mageTrace={walk:{},motions:{},uses:[],applications:[]};const u=Game_Event.prototype.update;Game_Event.prototype.update=function(){u.apply(this,arguments);if(this.characterName()==='$Arena_mage_walk_v01'&&this.isMoving()){const d=this.direction();mageTrace.walk[d]=mageTrace.walk[d]||[];if(!mageTrace.walk[d].includes(this.pattern()))mageTrace.walk[d].push(this.pattern());}};});
  await p.evaluate(()=>{$gamePlayer.locate(18,87);$gamePlayer.center(18,87);});
  for(const d of[2,4,6,8]){
   await p.evaluate(({id,d})=>{const e=$gameMap.event(id);e.locate(d===4?16:d===6?14:15,d===8?88:d===2?86:87);e.setDirection(d);}, {id:mage.eventId,d});
   for(let i=0;i<2;i++){assert.equal(await p.evaluate(({id,d})=>{const e=$gameMap.event(id);e.moveStraight(d);return e.isMovementSucceeded();},{id:mage.eventId,d}),true);await p.waitForFunction(id=>!$gameMap.event(id).isMoving(),mage.eventId);}
   await p.locator('#GameCanvas').screenshot({path:path.join(OUT,'mapa-'+d+'.png')});
  }
  const walk=await p.evaluate(()=>mageTrace.walk);for(const d of[2,4,6,8])assert.deepEqual(walk[d].sort(),[0,1,2]);
  checks.push('quatro direções/12 quadros em movimento nativo; apoio e colisões do personagem/mapa existentes');
  await p.evaluate(()=>{
   const update=Sprite_Enemy.prototype.update;Sprite_Enemy.prototype.update=function(){update.apply(this,arguments);const s=this._arenaMotionSample;if(this._battler?.enemyId()===19&&s){mageTrace.motions[s.key]=mageTrace.motions[s.key]||[];if(!mageTrace.motions[s.key].includes(s.index))mageTrace.motions[s.key].push(s.index);}};
   const use=Game_Battler.prototype.useItem;Game_Battler.prototype.useItem=function(item){const before=this.mp,r=use.apply(this,arguments);if(this.isEnemy()&&this.enemyId()===19)mageTrace.uses.push({skill:item.id,before,after:this.mp});return r;};
   const apply=Game_Action.prototype.apply;Game_Action.prototype.apply=function(target){const b=this.subject(),s=ArenaBattleMotion.sample(b);if(b.isEnemy()&&b.enemyId()===19)mageTrace.applications.push({skill:this.item().id,sample:s});return apply.apply(this,arguments);};
   const hurt=Window_BattleLog.prototype.performDamage;Window_BattleLog.prototype.performDamage=function(target){const before=JSON.stringify(target._actions),r=hurt.apply(this,arguments);if(target.isEnemy()&&target.enemyId()===19)mageTrace.hurtPreservesActions=before===JSON.stringify(target._actions);return r;};
   mageTrace.rewardReplays=[];const gain=BattleManager.gainRewards;BattleManager.gainRewards=function(){const r=gain.apply(this,arguments);if(r){const state=()=>JSON.stringify([ArenaLoot.snapshot(),$gameParty._items,$gameParty.gold(),$gameActors.actor(1).currentExp()]),before=state();gain.apply(this,arguments);mageTrace.rewardReplays.push(before===state());}return r;};
  });await contact();assert.deepEqual(await p.evaluate(()=>$gameTroop.members().map(e=>e.enemyId())),[19]);
  assert.equal(await p.evaluate(()=>SceneManager._scene._spriteset._enemySprites[0].scale.x),1);
  await p.evaluate(()=>{$gameActors.actor(1).addParam(0,500);$gameActors.actor(1).recoverAll();Math.random=()=>.5;});
  for(const skill of[1,10]){
   await p.evaluate(skill=>{const e=$gameTroop.members()[0];e.forceAction(skill,0);BattleManager._actionBattlers=[];BattleManager.forceAction(e);BattleManager.processForcedAction();},skill);
   await p.waitForFunction(skill=>mageTrace.applications.some(x=>x.skill===skill),skill);await battle();
  }
  const trace=await p.evaluate(()=>mageTrace);assert.deepEqual(trace.uses.map(x=>x.skill),[1,10]);assert.deepEqual(trace.uses.map(x=>x.before-x.after),[0,6]);assert.equal(trace.applications.length,2);
  for(const a of trace.applications){assert.equal(a.sample.key,a.skill===10?'cast':'strike');assert(a.sample.tick>=(a.skill===10?22:24));}
  assert.equal(await p.evaluate(()=>$gameTroop.members()[0].mp),18);
  assert.equal(await p.evaluate(()=>{const e=$gameTroop.members()[0];e.setMp(5);const blocked=!e.canUse($dataSkills[10]);e.makeActions();const fallback=e._actions.every(a=>a.item().id===1);e.setMp(18);return blocked&&fallback;}),true);
  await p.locator('#GameCanvas').screenshot({path:path.join(OUT,'combate-individual.png')});
  // Native actor attack presents hurt without removing the Mage's queued action.
  await p.evaluate(()=>{const a=$gameActors.actor(1);a.forceAction(1,0);BattleManager._actionBattlers=[];BattleManager.forceAction(a);BattleManager.processForcedAction();});await battle();
  assert.equal(await p.evaluate(()=>!!mageTrace.motions.hurt&&mageTrace.hurtPreservesActions&&$gameTroop.members()[0].hp<40),true);
  const finish=()=>p.evaluate(()=>{const ids=$gameTroop.members().map(e=>e._arenaEncounterOrigin.id);$gameTroop.members().forEach(e=>e.setHp(0));return ids;});
  const ids=await finish();await p.waitForFunction(()=>mageTrace.motions.defeat?.length===6);await p.locator('#GameCanvas').screenshot({path:path.join(OUT,'queda.png')});await returnMap();
  assert.equal(await p.evaluate(id=>{const s=ArenaPersistence.snapshot().enemies[id];return !!(s.defeated&&ArenaLoot.encounterReceipt(id,'optional.hammerfell39',s.generation)&&$gameMap.event($arenaHammerfellDungeon39.encounters.entries.find(e=>e.id===id).eventId)._erased);},mage.id),true);
  const rewardState=()=>p.evaluate(()=>JSON.stringify({loot:ArenaLoot.snapshot(),enemies:ArenaPersistence.snapshot().enemies,items:$gameParty._items,gold:$gameParty.gold(),exp:$gameActors.actor(1).currentExp()}));
   const settled=await rewardState();assert.equal(await p.evaluate(()=>BattleManager.gainRewards()),false);assert.equal(await rewardState(),settled);assert.deepEqual(await p.evaluate(()=>mageTrace.rewardReplays),[true]);
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()),true);await p.evaluate(()=>$gameParty.gainGold(91));assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.load()),true);await ready();assert.equal(await rewardState(),settled);
  for(const[k,count]of Object.entries({idle:1,strike:4,cast:4,hurt:4,defeat:6}))assert.equal((await p.evaluate(()=>mageTrace.motions))[k].length,count,k);
  checks.push('espera, golpe, conjuração, reação e seis fases de queda; orientação sem espelhamento; cada ação/efeito uma vez, Mana6 apenas na conjuração; vitória e recibo sem duplicação; RAM restaura derrota');
  await p.evaluate(()=>ArenaHammerfellDungeon39.leave());await title();assert.equal(await storage(),stored);await enter();await contact(true);
  const group=await p.evaluate(()=>$gameTroop.members().map(e=>({id:e.enemyId(),origin:e._arenaEncounterOrigin.id})));assert.deepEqual(group.map(x=>x.id).sort((a,b)=>a-b),[1,2,19]);assert.equal(new Set(group.map(x=>x.origin)).size,3);
  const layouts=await p.evaluate(()=>SceneManager._scene._spriteset._enemySprites.map(s=>({id:s._battler.enemyId(),scale:s.scale.x,bounds:s._arenaFormationLayout.bounds})));assert(layouts.find(s=>s.id===19).scale>0);assert(layouts.filter(s=>s.id!==19).every(s=>s.scale<0));
  await p.locator('#GameCanvas').screenshot({path:path.join(OUT,'combate-grupo.png')});const expBefore=await p.evaluate(()=>$gameActors.actor(1).currentExp()),expectedExp=await p.evaluate(()=>$gameTroop.members().reduce((total,e)=>total+e.exp(),0));await finish();await returnMap();
  assert.equal(await p.evaluate(ids=>ids.every(id=>{const s=ArenaPersistence.snapshot().enemies[id];return s.defeated&&ArenaLoot.encounterReceipt(id,'optional.hammerfell39',s.generation);}),group.map(x=>x.origin)),true);
  assert.equal(await p.evaluate(()=>$gameActors.actor(1).currentExp()),expBefore+expectedExp);assert.equal(await p.evaluate(()=>Object.keys(ArenaLoot.snapshot().origins).length),3);
  const grouped=await rewardState();await p.evaluate(()=>BattleManager.gainRewards());assert.equal(await rewardState(),grouped);assert.deepEqual(await p.evaluate(()=>mageTrace.rewardReplays),[true,true]);checks.push('grupo misto Rato/Goblin/Mage; três origens distintas, formação horizontal e recompensas/derrotas individuais únicas');
  await p.evaluate(()=>ArenaHammerfellDungeon39.leave());await title();await enter();await contact();await p.evaluate(()=>{const e=$gameTroop.members()[0];$gameActors.actor(1).setHp(1);e.forceAction(1,0);BattleManager._actionBattlers=[];BattleManager.forceAction(e);BattleManager.processForcedAction();});
  for(let i=0;i<160&&!await p.evaluate(()=>SceneManager._scene instanceof Scene_Gameover);i++){if(await p.evaluate(()=>$gameMessage.isBusy()))await key('Enter');await frames(8);}
  assert.equal(await p.evaluate(()=>SceneManager._scene instanceof Scene_Gameover),true);assert.equal(await storage(),stored);checks.push('fixture1HP recebe golpe nativo e chega ao Game Over; slots/armazenamento persistente não alterados');
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  fs.writeFileSync(path.join(OUT,'resultado.json'),JSON.stringify({base:BASE,checks,browser:browser.version(),trace:await p.evaluate(()=>mageTrace),group,layouts,errors,missing,fixtures:'controlled current-format RAM state; no historical or personal saves; forced native actions and fixed RNG for synchronization; not balance/gameplay approval',manual:'adiado'},null,2)+'\n');console.log(checks.join('\n'));
 }catch(e){await p.locator('#GameCanvas').screenshot({path:path.join(OUT,'falha.png')}).catch(()=>{});fs.writeFileSync(path.join(OUT,'falha.json'),JSON.stringify({checks,error:String(e),errors,missing},null,2));throw e;}
 finally{await context.close();await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exit(1);});
