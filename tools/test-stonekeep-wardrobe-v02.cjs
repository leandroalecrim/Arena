// Focal reuse of TABLE1 native/RAM test pattern; one server and disposable contexts.
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const {chromium}=require('playwright'),{createServer,root,contractFile}=require('./serve-stonekeep-object.cjs');
const read=f=>JSON.parse(fs.readFileSync(path.join(root,f),'utf8')),hash=f=>crypto.createHash('sha256').update(fs.readFileSync(path.join(root,f))).digest('hex');
const c=read(contractFile),source=read('data/Map015.json'),base='33c879cb15ff7067d4a27d202137baa0ae936efb',out=path.join(root,'doc/evidencias/stonekeep-wardrobe-v02');fs.mkdirSync(out,{recursive:true});
assert.equal(hash(c.approvedAsset),c.approvedSha256);assert.equal(hash('data/Map015.json'),c.sourceMapSha256);assert.equal(source.events.length,939);
assert.equal(cp.execFileSync('git',['diff','--name-only',base,'--','data','js','img','audio','.github','doc/mapas'],{cwd:root,encoding:'utf8'}).trim(),'');
assert.equal(cp.execFileSync('git',['diff','--name-only',c.approvedCommit,'--','art/candidates','art/masters'],{cwd:root,encoding:'utf8'}).trim(),'');
for(const s of c.cases){if(s.original)assert.deepEqual(s.logical,[3+3*(89-s.original[0]),3+3*s.original[1]]);assert.equal(s.visualEventId,s.eventIds[1]);assert.deepEqual(s.blockedCells,[[s.logical[0]-1,s.logical[1]],s.logical,[s.logical[0]+1,s.logical[1]]]);}
const focus=process.env.OBJECT_PROTO_FOCUS==='isolation',temp=path.join(root,'tmp/stonekeep-wardrobe-v02');
const write=(f,v)=>{const dir=f.startsWith('parcial-')?temp:out;fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,f),JSON.stringify(v,null,2)+'\n');};
(async()=>{
 const server=createServer();await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser,disabled;
 try{
  browser=await chromium.launch({channel:'chrome',headless:true});const context=await browser.newContext({viewport:{width:1080,height:850}}),p=await context.newPage(),errors=[],missing=[];
  p.setDefaultTimeout(30000);p.on('pageerror',e=>{errors.push(e.message);console.log('PAGE ERROR',e.message);});p.on('response',r=>{if(r.status()>=400)missing.push(r.url());});
  const title=()=>p.waitForFunction(()=>window.StonekeepObjectPrototype&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  const ready=()=>p.waitForFunction(()=>StonekeepObjectPrototype.active()&&SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring()&&!$gameMap.isEventRunning()&&!$gameMessage.isBusy());
  const core=()=>p.evaluate(()=>JSON.stringify({arena:ArenaPersistence.snapshot(),loot:ArenaLoot.snapshot(),items:$gameParty._items,gold:$gameParty.gold(),resources:ArenaResources.snapshot(),switches:$gameSelfSwitches._data}));
  const persistent=()=>p.evaluate(async()=>{const databases=(await indexedDB.databases()).map(v=>[v.name,v.version]).sort();const marker=await new Promise((resolve,reject)=>{const r=indexedDB.open('ArenaWardrobeControlledProbe',1);r.onerror=()=>reject(r.error);r.onsuccess=()=>{const d=r.result,t=d.transaction('probe'),q=t.objectStore('probe').get('fixture');q.onsuccess=()=>resolve(q.result);t.oncomplete=()=>d.close();};});return JSON.stringify({local:Object.fromEntries(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)])),databases,marker});});
  const screen=async(name)=>{await p.waitForFunction(()=>ImageManager.isReady());const url=await p.evaluate(()=>{SceneManager.renderScene();return Graphics._canvas.toDataURL('image/png');});fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(url.split(',')[1],'base64'));};
  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();
  // A controlled ordinary save predates the lab. No personal or historical save.
  await p.evaluate(()=>{DataManager.setupNewGame();ArenaCharacterCreation.confirmCurrent({name:'Fixture preservada',raceId:'breton',genderId:'female'});MVStateStore.replace('arenaNarrative',{mode:'campaign',phase:'ended',section:0,word:0,history:[]});ArenaPersistence.setQuest('MQ01',20,{rubyKey:true},false);ArenaPersistence.claimSource('MQ01.ruby-key');ArenaPersistence.consumeImportant('MQ01.ruby-key','MQ01.cell-door','consume');ArenaPersistence.setQuest('MQ01',40,{rubyKey:true,cellDoor:true,shiftGate:true},true);MVStateStore.once('arenaContinuation','campaign/MQ02.begin',s=>Object.assign(s,MVChapterContinuation.begin(s,'campaign/MQ02.begin','rihad.arrival')));MVStateStore.once('arenaContinuation','campaign/MQ02.arrive',s=>Object.assign(s,MVChapterContinuation.arrive(s)));ArenaPersistence.setQuest('MQ02',40,{stonekeepKnown:true},false);DataManager.loadMapData(15);});
  await p.waitForFunction(()=>DataManager.isMapLoaded());
  assert(await p.evaluate(()=>{const d=$arenaStonekeepWhole.context.entry;$gamePlayer.reserveTransfer(15,d.x,d.y,2,0);$gamePlayer.performTransfer();$gameSystem.onBeforeSave();return DataManager.saveGame(16);}));
  const campaignBefore=await core();
  await p.evaluate(()=>new Promise((resolve,reject)=>{const r=indexedDB.open('ArenaWardrobeControlledProbe',1);r.onupgradeneeded=()=>r.result.createObjectStore('probe');r.onerror=()=>reject(r.error);r.onsuccess=()=>{const d=r.result,t=d.transaction('probe','readwrite');t.objectStore('probe').put('retained','fixture');t.oncomplete=()=>{d.close();resolve();};};}));
  const storageBefore=await persistent();await p.evaluate(()=>{window.__prototypeStorageCalls=[];for(const k of ['save','remove']){const f=StorageManager[k];StorageManager[k]=function(){__prototypeStorageCalls.push(k);return f.apply(this,arguments);};}});
  assert(await p.evaluate(()=>ArenaDebugHub.entries().some(e=>e.symbol==='stonekeepObjectPrototype')));
  assert(await p.evaluate(()=>StonekeepObjectPrototype.start()));await ready();await p.waitForFunction(()=>ImageManager.isReady());
  assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false);assert.equal(await p.evaluate(()=>$gameSystem.isSaveEnabled()),false);const initial=await core();
  const compilation=await p.evaluate(async()=>{const raw=await(await fetch('data/Map015.json')).json(),a=StonekeepObjectPrototype.compileForTest(raw),b=StonekeepObjectPrototype.compileForTest(raw);if(JSON.stringify(a)!==JSON.stringify(b)||JSON.stringify(a.data)!==JSON.stringify(raw.data)||JSON.stringify(a.events.slice(0,raw.events.length))!==JSON.stringify(raw.events)||raw.arenaObjectPrototype)throw Error('RAM compile/source preservation');return{sourceSlots:raw.events.length,technicalSlots:a.events.length,stableCompilations:2,layersAndOriginalEventsUnchanged:true,sourceUntouched:true};});
  const results=[];
  for(let i=0;i<(focus?0:c.cases.length);i++){
   await p.evaluate(()=>StonekeepObjectPrototype.setTransparency(false));
   const s=c.cases[i];console.log('CASE',s.label);assert(await p.evaluate(i=>StonekeepObjectPrototype.at(i),i));
   const r=await p.evaluate(s=>{
    const fail=(v,m)=>{if(!v)throw Error(m+' / '+s.label);},[x,y]=s.logical,base=s.blockedCells,key=p=>p.join();
    const free=(a,b,ignoreTechnical=false)=>$gameMap.regionId(a,b)===4&&[2,4,6,8].every(d=>$gameMap.isPassable(a,b,d))&&!$gameMap.eventsXyNt(a,b).some(e=>e.isNormalPriority()&&!(ignoreTechnical&&e.eventId()>=StonekeepObjectPrototype.contract.sourceEventSlots));
    function graph(ignore){const start=s.arrival,q=[start],parents=new Map([[key(start),null]]);for(let i=0;i<q.length;i++)for(const n of [[q[i][0]+1,q[i][1]],[q[i][0]-1,q[i][1]],[q[i][0],q[i][1]+1],[q[i][0],q[i][1]-1]])if(n[0]>=x-4&&n[0]<=x+4&&n[1]>=y-4&&n[1]<=y+4&&!parents.has(key(n))&&free(...n,ignore)){parents.set(key(n),q[i]);q.push(n);}return parents;}
    const before=graph(true),after=graph(false),lost=[...before.keys()].filter(k=>!after.has(k)&&!base.some(q=>key(q)===k));
    const approaches=[];for(const b of base)for(const [dx,dy,d]of [[0,-1,2],[-1,0,6],[1,0,4],[0,1,8]]){
     const at=[b[0]+dx,b[1]+dy];if(base.some(q=>key(q)===key(at)))continue;
     if(!free(...at)){approaches.push({from:at,to:b,d,accessibleFloor:false,reason:'Existing scenario preserved'});continue;}
     $gamePlayer.locate(...at);$gamePlayer.moveStraight(d);fail(!$gamePlayer.isMovementSucceeded(),'Entered base');approaches.push({from:at,to:b,d,accessibleFloor:true,reachableFromArrival:after.has(key(at)),blocked:true});
    }
    function step(q){const d=q[0]>$gamePlayer.x?6:q[0]<$gamePlayer.x?4:q[1]>$gamePlayer.y?2:8;$gamePlayer.moveStraight(d);fail($gamePlayer.isMovementSucceeded(),'Contour step blocked');for(let n=0;n<100&&$gamePlayer.isMoving();n++)$gamePlayer.updateMove();fail(!$gamePlayer.isMoving(),'Unfinished step');}
    const ring=s.perimeter.filter(p=>free(...p)),routes=[],isolatedPerimeter=[];
    for(const goal of ring){if(!after.has(key(goal))){isolatedPerimeter.push(goal);continue;}const route=[];for(let at=goal;at;at=after.get(key(at)))route.unshift(at);$gamePlayer.locate(...route[0]);route.slice(1).forEach(step);route.slice().reverse().slice(1).forEach(step);routes.push(route);}
    for(const id of s.eventIds){const e=$gameMap.event(id),pg=e.page();fail(e.isNormalPriority()&&!e.isThrough()&&pg.list.length===1&&pg.list[0].code===0&&!pg.walkAnime&&!pg.stepAnime,'Physical/interaction contract');}
    const points=s.targetPOIs.map(id=>{const e=$gameMap.event(id),a=[];for(const [dx,dy]of [[0,-1],[0,1],[-1,0],[1,0]]){const p=[e.x+dx,e.y+dy];if(free(...p))a.push({position:p,before:before.has(key(p)),after:after.has(key(p))});}fail(!a.some(p=>p.before&&!p.after),'POI approach lost');return{id,position:[e.x,e.y],approaches:a};});
    return{label:s.label,original:s.original,logical:s.logical,eventIds:s.eventIds,visualEventId:s.visualEventId,base,approaches,routes,isolatedPerimeter,localConnectivity:{window:[x-4,y-4,x+4,y+4],before:before.size,after:after.size,legitimateBlockedCells:3,lostOther:lost},points,reachableLocal:[...after.keys()],fullContour:isolatedPerimeter.length===0,views:{}};
   },s);
   const expectedLost=s.original&&[[49,11],[51,11],[48,23]].some(p=>p.join()===s.original.join())?3:0;
   assert.equal(r.localConnectivity.lostOther.length,expectedLost,'Changed classification '+s.label);
   for(const side of ['norte','norte2','sul','oeste','leste']){
    const placed=await p.evaluate(side=>StonekeepObjectPrototype.inspect(side),side);
    if(!placed){r.views[side]={available:false,reason:'Existing wall/scenario; no player placed inside obstacle'};continue;}
    const v=await p.evaluate(({s,side})=>{
     const ss=SceneManager._scene._spriteset;ss._characterSprites.forEach(v=>v.update());ss._tilemap._sortChildren();
     StonekeepObjectPrototype.refreshVisuals();const a=ss._characterSprites.find(v=>v._character===$gameMap.event(s.visualEventId)),b=ss._characterSprites.find(v=>v._character===$gamePlayer),e=$gameMap.event(s.visualEventId);
     if(a.patternWidth()!==144||a.patternHeight()!==144||a.scale.x!==1||a.scale.y!==1||a.x!==e.screenX()||a.y!==e.screenY()||a.anchor.x!==.5||a.anchor.y!==1)throw Error('Frame/anchor/scale contract');
     const indices={table:ss._tilemap.children.indexOf(a),player:ss._tilemap.children.indexOf(b)},over=indices.table>indices.player;
     function pixels(sp){const f=sp._frame,cv=document.createElement('canvas');cv.width=f.width;cv.height=f.height;cv.getContext('2d').drawImage(sp.bitmap._image||sp.bitmap._canvas,f.x,f.y,f.width,f.height,0,0,f.width,f.height);return{width:f.width,height:f.height,left:Math.round(sp.x-sp.anchor.x*f.width),top:Math.round(sp.y-sp.anchor.y*f.height),alpha:cv.getContext('2d').getImageData(0,0,f.width,f.height).data};}
     const ap=pixels(a),bp=pixels(b);let total=0,covered=0;
     for(let y=0;y<bp.height;y++)for(let x=0;x<bp.width;x++){if(bp.alpha[(y*bp.width+x)*4+3]<32)continue;total++;const ax=bp.left+x-ap.left,ay=bp.top+y-ap.top;if(over&&ax>=0&&ay>=0&&ax<ap.width&&ay<ap.height&&ap.alpha[(ay*ap.width+ax)*4+3]>=32)covered++;}
     if(side.startsWith('norte')&&!over||side==='sul'&&over)throw Error('Native N/S sort reversed');
     return{available:true,player:[$gamePlayer.x,$gamePlayer.y],frame:[144,144],scale:[a.scale.x,a.scale.y],offset:[0,0],anchor:[.5,1],sort:indices,coveredPlayerPixels:covered,playerOpaquePixels:total,coverageRatio:total?covered/total:0,opacity:a.opacity,note:'Alpha measured only for visual occlusion, never collision; inspection positioning may cross disconnected components'};
    },{s,side});
    v.reachableFromArrival=r.reachableLocal.includes(v.player.join());
    const stem=(s.original?'mif'+s.original.join('-'):'controle-aberto')+'-'+side;
    v.offCapture=stem+'-off.png';await screen(stem+'-off');
    await p.evaluate(()=>StonekeepObjectPrototype.setTransparency(true));
    const expected=v.coveredPlayerPixels>=c.occlusion.minimumEntryPixels?128:255;
    await p.waitForFunction(({id,expected})=>StonekeepObjectPrototype.visualState().some(v=>v.eventId===id&&v.opacity===expected),{id:s.visualEventId,expected});
    v.transparency=await p.evaluate(({id})=>{const all=StonekeepObjectPrototype.visualState(),t=all.find(s=>s.eventId===id);if(all.some(s=>s.eventOpacity!==255)||all.some(s=>s.eventId!==id&&s.opacity!==255))throw Error('State leaked to game object/neighbour');const a=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gameMap.event(id));return{...t,all,priority:a._character._priorityType,z:a.z};},{id:s.visualEventId});
    assert.equal(v.transparency.opacity,expected);assert.equal(v.transparency.priority,1);
    v.onCapture=stem+'-on.png';await screen(stem+'-on');r.views[side]=v;
    await p.evaluate(()=>StonekeepObjectPrototype.setTransparency(false));
   }
   assert(await p.evaluate(i=>StonekeepObjectPrototype.at(i),i));await p.keyboard.press('Enter',{delay:50});assert.equal(await p.evaluate(()=>$gameMessage.isBusy()),false);assert.equal(await core(),initial);results.push(r);write('parcial-casos.json',{status:'Technical measurements, conflicts retained; not owner approval',results});
  }
  const visualChecks=await runVisualChecks(p,c,screen,out);
  const preservation=await p.evaluate(()=>{const ss=SceneManager._scene._spriteset,m=$arenaM02DungeonObjects.maps.find(m=>m.mapId===15);return m.decorations.map(s=>{const e=$gameMap.event(s.eventId),sp=ss._characterSprites.find(v=>v._character===e);sp.update();const cell=s.singleFrame||[sp.bitmap.width/3,sp.bitmap.height/4],offset=s.renderOffset||[0,0];if(sp.patternWidth()!==cell[0]||sp.patternHeight()!==cell[1]||sp.x-e.screenX()!==offset[0]||sp.y-e.screenY()!==offset[1])throw Error('Existing object contract changed');return{id:s.eventId,kind:s.kind,file:e.characterName(),frame:cell,offset};});});assert.equal(preservation.length,55);assert.equal(preservation.filter(s=>s.kind==='table1').length,32);assert.equal(preservation.filter(s=>s.kind==='table3').length,5);
  const repairs=[];for(const s of (focus?[]:c.cases))for(const cell of s.blockedCells){assert(await p.evaluate(({c,cell})=>{$gameMap._events.length=c.sourceEventSlots;$gamePlayer.locate(...cell);return StonekeepObjectPrototype.store();},{c,cell}));assert(await p.evaluate(()=>StonekeepObjectPrototype.load()));await ready();const r=await p.evaluate(()=>({repair:StonekeepObjectPrototype.lastRepair,count:$gameMap.events().filter(e=>e.eventId()>=939).length,save:DataManager.saveGame(19)}));assert.deepEqual(r.repair.from,cell);assert.equal(Math.abs(r.repair.to[0]-cell[0])+Math.abs(r.repair.to[1]-cell[1]),1);assert.equal(r.count,15);assert.equal(r.repair.reachableFromArrival,true);assert.equal(r.save,false);assert.equal(await core(),initial);repairs.push({...r,original:s.original});console.log('RAM REPAIR',repairs.length,'/15');write('parcial-reparos.json',{status:'Completed repairs so far, not final result',repairs});}
  assert(await p.evaluate(()=>StonekeepObjectPrototype.reenter()));await ready();assert.equal(await p.evaluate(()=>$gameMap.events().filter(e=>e.eventId()>=939).length),15);
  const discardedGold=await p.evaluate(()=>{const before=$gameParty.gold();$gameParty.gainGold(123);return{before,after:$gameParty.gold(),artificialFixtureGain:123};});
  await p.evaluate(()=>{window.__lastWardrobeSprites=SceneManager._scene._spriteset._characterSprites.filter(s=>s._character instanceof Game_Event&&s._character.characterName()==='!__StonekeepObjectTechnical');StonekeepObjectPrototype.leave();});await title();assert(await p.evaluate(()=>__lastWardrobeSprites.every(s=>s.opacity===255)));assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);assert.equal(await persistent(),storageBefore);assert.deepEqual(await p.evaluate(()=>__prototypeStorageCalls),[]);
  assert(await p.evaluate(()=>DataManager.loadGame(16)));await p.evaluate(()=>{$gameSystem.onAfterLoad();SceneManager.goto(Scene_Map);});await p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring());
  assert.equal(await p.evaluate(()=>!!$dataMap.arenaObjectPrototype),false);assert.equal(await p.evaluate(()=>$dataMap.events.length),939);assert.equal(await p.evaluate(()=>StonekeepObjectPrototype.active()),false);assert.equal(await core(),campaignBefore);assert.equal(await persistent(),storageBefore);
  disabled=createServer({debugDisabled:true});await new Promise(r=>disabled.listen(0,'127.0.0.1',r));const off=await browser.newContext(),q=await off.newPage();await q.goto('http://127.0.0.1:'+disabled.address().port+'/');await q.waitForFunction(()=>window.StonekeepObjectPrototype&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());assert.equal(await q.evaluate(()=>StonekeepObjectPrototype.start()),false);assert.equal(await q.evaluate(()=>SceneManager._scene._commandWindow._list.some(c=>c.symbol==='arenaDebugHub')),false);assert.equal(await q.evaluate(()=>getComputedStyle(document.getElementById('object-prototype-tools')).display),'none');
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  write(focus?'resultado-isolamento.json':'resultado.json',{focus:focus?'isolation':'combined',discardedGold,visualChecks,physicalComparedTo:'974e971460a26002596ca008780e49142fc51677',base,approved:c.approvedCommit,assetSha256:hash(c.approvedAsset),browser:browser.version(),compilation,results,preservation,repairs,reentryCount:15,normalSavingBlocked:true,persistentLocalStorageAndControlledIndexedDBUnchanged:true,normalCampaignFixtureRestored:true,titleDiscard:true,debugDisabledEntryRefused:true,errors,missing,captures:Object.fromEntries(fs.readdirSync(out).filter(f=>f.endsWith('.png')).map(f=>[f,hash(path.relative(root,path.join(out,f)))])),limits:'Physical conflicts retained, not a pass for all placements. Controlled fixtures and native accelerated local movement; local9x9 connectivity only. No personal/historical saves, campaign-wide test, original movement observation or owner approval of3x1 contract.'});for(const f of ['parcial-casos.json','parcial-reparos.json'])if(fs.existsSync(path.join(temp,f)))fs.unlinkSync(path.join(temp,f));await context.close();await off.close();console.log(focus?'PASS WARDROBE isolation focus':'PASS WARDROBE V02:local transparency/lifecycle/video/5cases/15repairs/55oldprops/RAMisolation;3physical conflicts unchanged');
 }finally{if(browser)await browser.close();for(const s of [server,disabled])if(s){s.closeAllConnections();await new Promise(r=>s.close(r));}}
})().catch(e=>{console.error(e);process.exitCode=1;});

// V02 visual checks use the same session/server. No map or collision alternatives
// are instantiated without physical support; old3x1 conflicts must remain visible.
async function runVisualChecks(p,c,screen,out){
 const settle=async(id,opacity)=>p.waitForFunction(({id,opacity})=>StonekeepObjectPrototype.visualState().some(s=>s.eventId===id&&s.opacity===opacity),{id,opacity});
 const open=c.cases[0],border=await p.evaluate(s=>{
  const P=StonekeepObjectPrototype;P.at(0);P.setTransparency(false);P.inspect('norte');const ss=SceneManager._scene._spriteset,id=s.visualEventId;
  function sample(dx){$gamePlayer._realX=s.logical[0]+dx;ss.update();return{dx,...P.visualState().find(s=>s.eventId===id)};}
  const scan=[];for(let n=0;n<=256;n++)scan.push(sample(n/128));
  const edge=scan.filter(s=>s.overlapPixels>0).pop(),entry=scan.filter(s=>s.overlapPixels>=16).pop(),outside=scan.find(s=>s.dx>edge.dx&&s.overlapPixels===0);
  if(!edge||!entry||!outside)throw Error('Missing actual visual boundary');
  P.setTransparency(true);const jitter=[];for(let n=0;n<12;n++)jitter.push(sample(n%2?outside.dx:edge.dx));
  if(jitter.some(s=>s.opacity!==255))throw Error('Single-frame boundary jitter triggered transparency');
  const hold=[sample(entry.dx),sample(entry.dx),sample(entry.dx)];if(hold[0].opacity!==255||hold[2].opacity!==128)throw Error('Entry stabilization failed');
  const retained=sample(edge.dx),restored=sample(outside.dx);if(retained.opacity!==128||restored.opacity!==255)throw Error('Boundary hold/exit failed');
  P.inspect('sul');ss.update();if(P.visualState().some(s=>s.opacity!==255))throw Error('South activation');
  return{method:'Controlled sub-tile rendered player positions on open floor; frame updates, not time acceleration of video',entryFrames:3,edge:{dx:edge.dx,pixels:edge.overlapPixels},entry:{dx:entry.dx,pixels:entry.overlapPixels},outside:{dx:outside.dx,pixels:0},jitterFrames:12,jitterOpacities:jitter.map(s=>s.opacity),holdOpacities:hold.map(s=>s.opacity),retainedOpacity:retained.opacity,restoredOpacity:restored.opacity};
 },open);
 const independence=[];
 for(const i of [2,3]){assert(await p.evaluate(i=>StonekeepObjectPrototype.at(i),i));await p.evaluate(()=>{StonekeepObjectPrototype.setTransparency(true);StonekeepObjectPrototype.inspect('norte');});await settle(c.cases[i].visualEventId,128);const all=await p.evaluate(()=>StonekeepObjectPrototype.visualState());assert.equal(all.filter(s=>s.active).length,1);assert.equal(all.find(s=>s.active).eventId,c.cases[i].visualEventId);independence.push({case:i,states:all});}
 assert(await p.evaluate(()=>StonekeepObjectPrototype.at(0)));await p.evaluate(()=>{StonekeepObjectPrototype.setTransparency(true);StonekeepObjectPrototype.inspect('norte');});await settle(open.visualEventId,128);
 const noSaveState=await p.evaluate(()=>{let normalContentsBlocked=false;try{DataManager.makeSaveContents();}catch(e){normalContentsBlocked=/laboratório sem saves normais/.test(e.message);}if(!normalContentsBlocked)throw Error('Normal contents guard changed');const c=JsonEx.parse(JsonEx.stringify({map:$gameMap})),ids=StonekeepObjectPrototype.contract.cases.flatMap(s=>s.eventIds),fields=ids.flatMap(id=>Object.keys(c.map._events[id]).filter(k=>/occlusion|fadeState|transparency|pending/i.test(k)));if(fields.length||ids.some(id=>c.map._events[id]._opacity!==255))throw Error('Transient visual state serialized');return{normalContentsBlocked,allEventOpacities255:true,transientFields:fields,inspection:'JsonEx map projection only; actual RAM save/load verified separately',storage:'WeakMap keyed by sprite only'};});
 assert(await p.evaluate(()=>StonekeepObjectPrototype.store()));await p.evaluate(()=>StonekeepObjectPrototype.inspect('sul'));await settle(open.visualEventId,255);assert(await p.evaluate(()=>StonekeepObjectPrototype.load()));
 await p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring());await settle(open.visualEventId,128);
 await p.evaluate(()=>{window.__oldFadeSprites=SceneManager._scene._spriteset._characterSprites.filter(s=>s._character instanceof Game_Event&&s._character.characterName()==='!__StonekeepObjectTechnical');StonekeepObjectPrototype.at(1);});await settle(c.cases[1].visualEventId,255);assert(await p.evaluate(()=>__oldFadeSprites.every(s=>s.opacity===255)));
 assert(await p.evaluate(()=>StonekeepObjectPrototype.reenter()));await p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring());await settle(c.cases[1].visualEventId,255);
 assert(await p.evaluate(()=>StonekeepObjectPrototype.at(0)));await p.evaluate(()=>{StonekeepObjectPrototype.inspect('norte');StonekeepObjectPrototype.setTransparency(false);});await settle(open.visualEventId,255);
 const recording=await p.evaluate(()=>{
  if(!window.MediaRecorder||!Graphics._canvas.captureStream)return{available:false};
  const stream=Graphics._canvas.captureStream(30),chunks=[],mime=MediaRecorder.isTypeSupported('video/webm;codecs=vp9')?'video/webm;codecs=vp9':'video/webm';
  const recorder=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:1800000});window.__wardrobeRecording={recorder,stream,chunks,mime,start:performance.now()};recorder.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};recorder.start();return{available:true,mime,audioTracks:stream.getAudioTracks().length};
 });
 let video={...recording};const sequence=[];
 const state=async(label)=>sequence.push({label,...await p.evaluate(id=>({position:[$gamePlayer.x,$gamePlayer.y],visual:StonekeepObjectPrototype.visualState().find(s=>s.eventId===id)}),open.visualEventId)});
 if(recording.available){
  await p.waitForTimeout(600);await state('N1 without transparency');await p.evaluate(()=>StonekeepObjectPrototype.setTransparency(true));await settle(open.visualEventId,128);await p.waitForTimeout(650);await state('N1 opacity128');
  async function walk(d,n){for(let i=0;i<n;i++){assert(await p.evaluate(d=>{$gamePlayer.moveStraight(d);return $gamePlayer.isMovementSucceeded();},d));await p.waitForFunction(()=>!$gamePlayer.isMoving());}}
  await walk(6,2);await p.waitForTimeout(350);await state('East outside visual overlap');await walk(2,2);await walk(4,2);await settle(open.visualEventId,255);await p.waitForTimeout(500);await state('South opacity255');
  await walk(6,2);await walk(8,2);await walk(4,2);await settle(open.visualEventId,128);await p.waitForTimeout(450);await state('N1 opacity128 again');await walk(8,2);await settle(open.visualEventId,255);await p.waitForTimeout(500);await state('N3 restored255');await walk(2,2);await settle(open.visualEventId,128);await p.waitForTimeout(450);
  const clip=await p.evaluate(()=>new Promise((resolve,reject)=>{const v=__wardrobeRecording;v.recorder.onstop=async()=>{v.stream.getTracks().forEach(t=>t.stop());const blob=new Blob(v.chunks,{type:v.mime});const vid=document.createElement('video');vid.muted=true;vid.onloadedmetadata=()=>{const reader=new FileReader();reader.onloadend=()=>resolve({base64:reader.result.split(',')[1],durationMs:performance.now()-v.start,width:vid.videoWidth,height:vid.videoHeight,bytes:blob.size});reader.readAsDataURL(blob);};vid.onerror=()=>reject(Error('Recorded clip decode failed'));vid.src=URL.createObjectURL(blob);};v.recorder.stop();}));
  const file='ativacao-restauracao.webm';fs.writeFileSync(path.join(out,file),Buffer.from(clip.base64,'base64'));video={...recording,file,wallClockMs:clip.durationMs,width:clip.width,height:clip.height,bytes:clip.bytes,sha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(out,file))).digest('hex'),method:'Native Game_Player.moveStraight commands completed by normal render/update loop, no FPS or movement acceleration, canvas-only silent capture'};assert.equal(video.width,816);assert.equal(video.height,624);assert(video.bytes>1000);
 }
 return{border,independence,noSaveState,caseChangeRestored:true,reentryRestoredAtNonOverlap:true,memoryLoadReevaluatedRatherThanSavedOpacity:true,video,sequence};
}
