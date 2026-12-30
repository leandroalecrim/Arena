// Focal reuse of TABLE1 native/RAM test pattern; one server and disposable contexts.
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const {chromium}=require('playwright'),{createServer,root,contractFile}=require('./serve-stonekeep-object.cjs');
const read=f=>JSON.parse(fs.readFileSync(path.join(root,f),'utf8')),hash=f=>crypto.createHash('sha256').update(fs.readFileSync(path.join(root,f))).digest('hex');
const c=read(contractFile),source=read('data/Map015.json'),base=c.baseDevelop,out=path.join(root,'doc/evidencias/stonekeep-skel03-prototipo');fs.mkdirSync(out,{recursive:true});
assert.equal(hash(c.approvedAsset),c.approvedSha256);assert.equal(hash('data/Map015.json'),c.sourceMapSha256);assert.equal(source.events.length,c.sourceEventSlots);
assert.equal(cp.execFileSync('git',['diff','--name-only',base,'--','data','js','img','audio','.github','doc/mapas'],{cwd:root,encoding:'utf8'}).trim(),'');
for(const f of [c.approvedAsset,'art/masters/stonekeep-skel03-v01/skel03-source.png'])assert.equal(hash(f),crypto.createHash('sha256').update(cp.execFileSync('git',['show',c.approvedCommit+':'+f],{cwd:root,maxBuffer:8*1024*1024})).digest('hex'));
for(const s of c.cases){assert.deepEqual(s.logical,[3+3*(89-s.original[0]),3+3*s.original[1]]);assert.deepEqual(s.blockedCells,[]);assert.equal(s.eventIds.length,1);}
const focus=process.env.OBJECT_PROTO_FOCUS==='isolation',temp=path.join(root,'tmp/stonekeep-skel03-prototipo');
const write=(f,v)=>{const dir=f.startsWith('parcial-')?temp:out;fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,f),JSON.stringify(v,null,2)+'\n');};
(async()=>{
 const server=createServer();await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser,disabled;
 try{
  browser=await chromium.launch({channel:'chrome',headless:true});const context=await browser.newContext({viewport:{width:1080,height:850}}),p=await context.newPage(),errors=[],missing=[];
  p.setDefaultTimeout(30000);p.on('pageerror',e=>{errors.push(e.message);console.log('PAGE ERROR',e.message);});p.on('response',r=>{if(r.status()>=400)missing.push(r.url());});
  const title=()=>p.waitForFunction(()=>window.StonekeepObjectPrototype&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  const ready=()=>p.waitForFunction(()=>StonekeepObjectPrototype.active()&&SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring()&&!$gameMap.isEventRunning()&&!$gameMessage.isBusy());
  const core=()=>p.evaluate(()=>JSON.stringify({arena:ArenaPersistence.snapshot(),loot:ArenaLoot.snapshot(),items:$gameParty._items,gold:$gameParty.gold(),resources:ArenaResources.snapshot(),switches:$gameSelfSwitches._data}));
  const persistent=()=>p.evaluate(async()=>{const databases=(await indexedDB.databases()).map(v=>[v.name,v.version]).sort();const marker=await new Promise((resolve,reject)=>{const r=indexedDB.open('ArenaSkel03ControlledProbe',1);r.onerror=()=>reject(r.error);r.onsuccess=()=>{const d=r.result,t=d.transaction('probe'),q=t.objectStore('probe').get('fixture');q.onsuccess=()=>resolve(q.result);t.oncomplete=()=>d.close();};});return JSON.stringify({local:Object.fromEntries(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)])),databases,marker});});
  const screen=async(name)=>{await p.waitForFunction(()=>ImageManager.isReady());const url=await p.evaluate(()=>{SceneManager.renderScene();return Graphics._canvas.toDataURL('image/png');});fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(url.split(',')[1],'base64'));};
  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();
  // A controlled ordinary save predates the lab. No personal or historical save.
  await p.evaluate(()=>{DataManager.setupNewGame();ArenaCharacterCreation.confirmCurrent({name:'Fixture preservada',raceId:'breton',genderId:'female'});MVStateStore.replace('arenaNarrative',{mode:'campaign',phase:'ended',section:0,word:0,history:[]});ArenaPersistence.setQuest('MQ01',20,{rubyKey:true},false);ArenaPersistence.claimSource('MQ01.ruby-key');ArenaPersistence.consumeImportant('MQ01.ruby-key','MQ01.cell-door','consume');ArenaPersistence.setQuest('MQ01',40,{rubyKey:true,cellDoor:true,shiftGate:true},true);MVStateStore.once('arenaContinuation','campaign/MQ02.begin',s=>Object.assign(s,MVChapterContinuation.begin(s,'campaign/MQ02.begin','rihad.arrival')));MVStateStore.once('arenaContinuation','campaign/MQ02.arrive',s=>Object.assign(s,MVChapterContinuation.arrive(s)));ArenaPersistence.setQuest('MQ02',40,{stonekeepKnown:true},false);DataManager.loadMapData(15);});
  await p.waitForFunction(()=>DataManager.isMapLoaded());
  assert(await p.evaluate(()=>{const d=$arenaStonekeepWhole.context.entry;$gamePlayer.reserveTransfer(15,d.x,d.y,2,0);$gamePlayer.performTransfer();$gameSystem.onBeforeSave();return DataManager.saveGame(16);}));
  const campaignBefore=await core();
  await p.evaluate(()=>new Promise((resolve,reject)=>{const r=indexedDB.open('ArenaSkel03ControlledProbe',1);r.onupgradeneeded=()=>r.result.createObjectStore('probe');r.onerror=()=>reject(r.error);r.onsuccess=()=>{const d=r.result,t=d.transaction('probe','readwrite');t.objectStore('probe').put('retained','fixture');t.oncomplete=()=>{d.close();resolve();};};}));
  const storageBefore=await persistent();await p.evaluate(()=>{window.__prototypeStorageCalls=[];for(const k of ['save','remove']){const f=StorageManager[k];StorageManager[k]=function(){__prototypeStorageCalls.push(k);return f.apply(this,arguments);};}});
  assert(await p.evaluate(()=>ArenaDebugHub.entries().some(e=>e.symbol==='stonekeepObjectPrototype')));
  assert(await p.evaluate(()=>StonekeepObjectPrototype.start()));await ready();await p.waitForFunction(()=>ImageManager.isReady());
  assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false);assert.equal(await p.evaluate(()=>$gameSystem.isSaveEnabled()),false);const initial=await core();
  const compilation=await p.evaluate(async()=>{const raw=await(await fetch('data/Map015.json')).json(),a=StonekeepObjectPrototype.compileForTest(raw),b=StonekeepObjectPrototype.compileForTest(raw);if(JSON.stringify(a)!==JSON.stringify(b)||JSON.stringify(a.data)!==JSON.stringify(raw.data)||JSON.stringify(a.events.slice(0,raw.events.length))!==JSON.stringify(raw.events)||raw.arenaObjectPrototype)throw Error('RAM compile/source preservation');return{sourceSlots:raw.events.length,technicalSlots:a.events.length,stableCompilations:2,layersAndOriginalEventsUnchanged:true,sourceUntouched:true};});
  const results=[];
  for(let i=0;i<c.cases.length;i++){
   const s=c.cases[i];assert(await p.evaluate(i=>StonekeepObjectPrototype.at(i),i));
   const result=await p.evaluate(s=>{
    const fail=(v,m)=>{if(!v)throw Error(m+' / '+s.original);},[x,y]=s.logical;
    const step=to=>{const dx=to[0]-$gamePlayer.x,dy=to[1]-$gamePlayer.y;fail(Math.abs(dx)+Math.abs(dy)===1,'Nonadjacent step');const d=dx===1?6:dx===-1?4:dy===1?2:8;$gamePlayer.moveStraight(d);fail($gamePlayer.isMovementSucceeded(),'Native step blocked '+to);for(let n=0;n<100&&$gamePlayer.isMoving();n++)$gamePlayer.updateMove();fail(!$gamePlayer.isMoving(),'Unfinished movement');};
    const routes=[[[x-1,y],[x,y],[x+1,y]],[[x,y-1],[x,y],[x,y+1]],[[x+1,y-1],[x+1,y],[x+1,y+1]]];
    for(const route of routes){$gamePlayer.locate(...route[0]);route.slice(1).forEach(step);route.slice().reverse().slice(1).forEach(step);}
    const prop=$gameMap.event(s.visualEventId),pg=prop.page();fail(prop.isThrough()&&!prop.isNormalPriority()&&pg.priorityType===0&&!pg.walkAnime&&!pg.stepAnime&&pg.list.length===1&&pg.list[0].code===0,'Ground/no-action contract');
    const regionFlags=[];for(let b=y-1;b<=y+1;b++)for(let a=x-1;a<=x+2;a++)regionFlags.push({at:[a,b],region:$gameMap.regionId(a,b),pass:[2,4,6,8].map(d=>$gameMap.isPassable(a,b,d))});
    const near=s.nearbyEvents.map(v=>{const e=$gameMap.event(v.id);fail(!!e&&e.x===v.position[0]&&e.y===v.position[1],'Nearby event moved');return{id:v.id,position:v.position,pageCommands:e.page()&&e.list().map(c=>c.code)};});
    return{original:s.original,logical:s.logical,event:s.visualEventId,routes,regionFlags,nearbyPreserved:near,passable:true,noBlockedCells:true};
   },s);
   result.sort=[];
   for(const [side,dx,dy]of [['norte',0,-1],['sobre-oeste',0,0],['sobre-leste',1,0],['sul',0,1]]){
    const order=await p.evaluate(({s,dx,dy})=>{
     const [x,y]=s.logical;$gamePlayer.locate(x+dx,y+dy);$gamePlayer.center(x,y);const ss=SceneManager._scene._spriteset;
     ss._characterSprites.forEach(v=>v.update());ss._tilemap._sortChildren();const e=$gameMap.event(s.visualEventId),a=ss._characterSprites.find(v=>v._character===e),b=ss._characterSprites.find(v=>v._character===$gamePlayer);
     if(a.patternWidth()!==96||a.patternHeight()!==96||a.scale.x!==1||a.scale.y!==1||a.x-e.screenX()!==24||a.y-e.screenY()!==0||a.anchor.x!==.5||a.anchor.y!==1||a.z!==1||a._frame.width!==96||a._frame.height!==96)throw Error('Frame/anchor/offset/ground contract');
     if(ss._tilemap.children.indexOf(a)>=ss._tilemap.children.indexOf(b))throw Error('Prop above player');
     return{player:[x+dx,y+dy],frame:[96,96],offset:[24,0],scale:[1,1],anchor:[.5,1],z:a.z,propBeforePlayer:true};
    },{s,dx,dy});result.sort.push({side,...order});await screen('mif'+s.original.join('-')+'-'+side);
   }
   result.enemyOrder=await p.evaluate(s=>{
    const ss=SceneManager._scene._spriteset,e=$gameMap.events().find(e=>e.characterName()&&$arenaStonekeepWhole.encounters.entries.some(v=>v.eventId===e.eventId()));if(!e)throw Error('Missing active enemy visual reference');
    const fixture=new Game_Character();fixture.setImage(e.characterName(),e.characterIndex());fixture.setPriorityType(1);fixture.locate(...s.logical);const sprite=new Sprite_Character(fixture);ss._tilemap.addChild(sprite);sprite.update();ss._tilemap._sortChildren();window.__skelEnemyFixture=sprite;const prop=ss._characterSprites.find(v=>v._character===$gameMap.event(s.visualEventId));if(ss._tilemap.children.indexOf(prop)>=ss._tilemap.children.indexOf(sprite))throw Error('Ground prop above enemy');return{image:e.characterName(),controlledVisualOnly:true,notGameMapEvent:true,propBelowEnemy:true};
   },s);await p.waitForFunction(()=>ImageManager.isReady());await screen('mif'+s.original.join('-')+'-inimigo-tecnico');await p.evaluate(()=>{const a=window.__skelEnemyFixture;a.parent.removeChild(a);a.destroy();delete window.__skelEnemyFixture;});
   for(const cell of s.visualCells){await p.evaluate(cell=>$gamePlayer.locate(...cell),cell);await p.keyboard.press('Enter',{delay:30});assert.equal(await p.evaluate(()=>$gameMessage.isBusy()||$gameMap.isEventRunning()),false);assert.equal(await core(),initial);}results.push(result);write('parcial-casos.json',{results,compilation});console.log('PASS CASE',s.original);
  }
  assert(await p.evaluate(()=>StonekeepObjectPrototype.at(2)));
  const torch=await p.evaluate(()=>{
   const c=StonekeepObjectPrototype.contract,t=c.torch,e=$gameMap.event(t.eventId),s=c.cases[2],[x,y]=t.logical;
   if(!e||e.x!==x||e.y!==y||!e.isNormalPriority()||e.isThrough())throw Error('Torch original solid base changed');
   const results=[];
   for(const[dx,dy,d]of [[0,-1,2],[-1,0,6],[1,0,4],[0,1,8]]){
    const at=[x+dx,y+dy],accessible=$gameMap.regionId(...at)===4&&[2,4,6,8].every(v=>$gameMap.isPassable(...at,v))&&!$gameMap.eventsXyNt(...at).some(v=>v.isNormalPriority());
    if(!accessible){results.push({from:at,accessible:false,reason:'Existing scenario/event'});continue;}
    $gamePlayer.locate(...at);$gamePlayer.moveStraight(d);if($gamePlayer.isMovementSucceeded())throw Error('Walked through original torch');results.push({from:at,accessible:true,torchStillBlocks:true});
   }
   const ss=SceneManager._scene._spriteset;ss._characterSprites.forEach(v=>v.update());const sp=ss._characterSprites.find(v=>v._character===e),prop=ss._characterSprites.find(v=>v._character===$gameMap.event(s.visualEventId));
   if(sp.patternWidth()!==t.frame[0]||sp.patternHeight()!==t.frame[1]||sp.x!==e.screenX()||sp.y!==e.screenY())throw Error('Torch frame/offset changed');
   const rect=(sprite,b)=>[sprite.x-sprite.patternWidth()/2+b[0],sprite.y-sprite.patternHeight()+b[1],sprite.x-sprite.patternWidth()/2+b[2],sprite.y-sprite.patternHeight()+b[3]];
   const a=rect(prop,c.image.alphaBBox),b=rect(sp,t.alphaBBox),overlap=a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];if(overlap)throw Error('SKEL03 overlaps torch visual');
   $gamePlayer.locate(s.logical[0]+1,s.logical[1]);$gamePlayer.center(s.logical[0],s.logical[1]+1);
   return{eventId:t.eventId,position:t.logical,approaches:results,torchFrame:t.frame,torchStillSolid:true,torchCommands:e.list(),visualRects:{skel03:a,torch:b,overlap:false}};
  });await screen('mif25-57-composicao-tocha');assert.equal(await core(),initial);write('parcial-tocha.json',torch);
  const preservation=await p.evaluate(()=>{const ss=SceneManager._scene._spriteset,m=$arenaM02DungeonObjects.maps.find(m=>m.mapId===15);return m.decorations.map(s=>{const e=$gameMap.event(s.eventId),sp=ss._characterSprites.find(v=>v._character===e);sp.update();const cell=s.singleFrame||[sp.bitmap.width/3,sp.bitmap.height/4],offset=s.renderOffset||[0,0];if(sp.patternWidth()!==cell[0]||sp.patternHeight()!==cell[1]||sp.x-e.screenX()!==offset[0]||sp.y-e.screenY()!==offset[1])throw Error('Existing object changed');return{id:s.eventId,kind:s.kind,frame:cell,offset};});});assert.equal(preservation.filter(s=>s.kind==='table1').length,32);assert.equal(preservation.filter(s=>s.kind==='table3').length,5);assert.equal(preservation.filter(s=>s.kind==='skel01').length,10);assert.equal(preservation.length,65);
  const reloads=[];
  for(const s of c.cases)for(const cell of s.visualCells){
   assert(await p.evaluate(({c,cell})=>{$gameMap._events.length=c.sourceEventSlots;$gamePlayer.locate(...cell);return StonekeepObjectPrototype.store();},{c,cell}));assert(await p.evaluate(()=>StonekeepObjectPrototype.load()));await ready();
   const v=await p.evaluate(()=>({position:[$gamePlayer.x,$gamePlayer.y],repair:StonekeepObjectPrototype.lastRepair,count:$gameMap.events().filter(e=>e.eventId()>=StonekeepObjectPrototype.contract.sourceEventSlots).length}));assert.deepEqual(v.position,cell);assert.equal(v.repair,null);assert.equal(v.count,c.cases.length);assert.equal(await core(),initial);reloads.push({original:s.original,...v});
  }
  assert(await p.evaluate(()=>StonekeepObjectPrototype.reenter()));await ready();assert.equal(await p.evaluate(()=>$gameMap.events().filter(e=>e.eventId()>=StonekeepObjectPrototype.contract.sourceEventSlots).length),c.cases.length);
  const discardedGold=await p.evaluate(()=>{const before=$gameParty.gold();$gameParty.gainGold(123);return{before,after:$gameParty.gold(),artificialFixtureGain:123};});
  await p.evaluate(()=>StonekeepObjectPrototype.leave());await title();assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);assert.equal(await persistent(),storageBefore);assert.deepEqual(await p.evaluate(()=>__prototypeStorageCalls),[]);
  assert(await p.evaluate(()=>DataManager.loadGame(16)));await p.evaluate(()=>{$gameSystem.onAfterLoad();SceneManager.goto(Scene_Map);});await p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring());
  assert.equal(await p.evaluate(()=>!!$dataMap.arenaObjectPrototype),false);assert.equal(await p.evaluate(()=>$dataMap.events.length),c.sourceEventSlots);assert.equal(await p.evaluate(()=>StonekeepObjectPrototype.active()),false);assert.equal(await core(),campaignBefore);assert.equal(await persistent(),storageBefore);
  disabled=createServer({debugDisabled:true});await new Promise(r=>disabled.listen(0,'127.0.0.1',r));const off=await browser.newContext(),q=await off.newPage();await q.goto('http://127.0.0.1:'+disabled.address().port+'/');await q.waitForFunction(()=>window.StonekeepObjectPrototype&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow._list.length);assert.equal(await q.evaluate(()=>StonekeepObjectPrototype.start()),false);assert.equal(await q.evaluate(()=>SceneManager._scene._commandWindow._list.some(c=>c.symbol==='arenaDebugHub')),false);assert.equal(await q.evaluate(()=>getComputedStyle(document.getElementById('object-prototype-tools')).display),'none');
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  write('resultado.json',{base,approved:c.approvedCommit,assetSha256:hash(c.approvedAsset),browser:browser.version(),compilation,results,torch,preservation,reloads,reentryCount:c.cases.length,discardedGold,normalSavingBlocked:true,persistentLocalStorageAndControlledIndexedDBUnchanged:true,normalCampaignFixtureRestored:true,titleDiscard:true,debugDisabledEntryRefused:true,errors,missing,captures:Object.fromEntries(fs.readdirSync(out).filter(f=>f.endsWith('.png')).map(f=>[f,hash(path.relative(root,path.join(out,f)))])),limits:'Controlled synthetic fixtures; accelerated native local steps, not campaign traversal, historical saves, original physics observation or owner contract approval. Enemy visual fixture has no contact/battle/patrol. Six inventory placements not evaluated.'});await context.close();await off.close();console.log('PASS SKEL03 three RAM cases,6no-reposition loads,torch,ground sorting,isolation and65existing props');
 }finally{if(browser)await browser.close();for(const s of [server,disabled])if(s){s.closeAllConnections();await new Promise(r=>s.close(r));}}
})().catch(e=>{console.error(e);process.exitCode=1;});
