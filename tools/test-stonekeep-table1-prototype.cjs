// Focal native-engine test, fresh browser contexts and RAM fixtures only.
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const {chromium}=require('playwright'),{createServer,root}=require('./serve-stonekeep-table1.cjs');
const read=f=>JSON.parse(fs.readFileSync(path.join(root,f),'utf8')),c=read('doc/prototipos/STONEKEEP_TABLE1_PROTO.json');
const approved='fb9a9f8500b3011ba92e994d64f65b204b7c78a1',out=path.join(root,'doc/evidencias/stonekeep-table1-prototipo');fs.mkdirSync(out,{recursive:true});
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(path.join(root,f))).digest('hex');
assert.equal(hash(c.approvedAsset),c.approvedSha256);
assert.equal(cp.execFileSync('git',['diff','--name-only',approved,'--','data','js','img','audio','.github','art/candidates','art/masters'],{cwd:root,encoding:'utf8'}).trim(),'');
const source=read('data/Map015.json');assert.equal(source.events.length,c.sourceEventSlots);
const inventory=read('doc/evidencias/stonekeep-revisao-residual/revisao.json').families.find(f=>f.resource==='TABLE1.IMG');
for(const s of c.cases){assert(inventory.positions.some(p=>p.original.join()===s.original.join()));assert.deepEqual(s.logical,[3+3*(89-s.original[0]),3+3*s.original[1]]);}
(async()=>{
 const server=createServer();await new Promise(r=>server.listen(0,'127.0.0.1',r));
 let browser,disabled;
 try{
  browser=await chromium.launch({channel:'chrome',headless:true});
  const context=await browser.newContext({viewport:{width:1080,height:850}}),p=await context.newPage(),errors=[],missing=[];
  p.setDefaultTimeout(20000);p.on('pageerror',e=>{errors.push(e.message);console.log('PAGE ERROR',e.message);});p.on('response',r=>{if(r.status()>=400)missing.push(r.url());});
  const title=()=>p.waitForFunction(()=>window.StonekeepTable1Prototype&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  const ready=()=>p.waitForFunction(()=>window.StonekeepTable1Prototype?.active()&&SceneManager._scene instanceof Scene_Map&&SceneManager.isCurrentSceneStarted()&&!SceneManager.isSceneChanging()&&!$gamePlayer.isTransferring()&&!$gameMessage.isBusy());
  const core=()=>p.evaluate(()=>JSON.stringify({arena:ArenaPersistence.snapshot(),loot:ArenaLoot.snapshot(),items:$gameParty._items,gold:$gameParty.gold(),resources:ArenaResources.snapshot(),switches:$gameSelfSwitches._data}));
  async function screen(name){await p.waitForFunction(()=>ImageManager.isReady());await p.waitForTimeout(100);await p.screenshot({path:path.join(out,name+'.png')});}
  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();
  const initialStorage=await p.evaluate(()=>JSON.stringify({...localStorage}));
  assert(await p.evaluate(()=>ArenaDebugHub.entries().some(e=>e.symbol==='stonekeepTable1Prototype')));
  assert(await p.evaluate(()=>StonekeepTable1Prototype.start()));await ready();await p.waitForFunction(()=>ImageManager.isReady());
  assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false);
  const initial=await core();
  const compilation=await p.evaluate(async()=>{
   const raw=await(await fetch('data/Map015.json')).json(),P=StonekeepTable1Prototype,a=P.compileForTest(raw),b=P.compileForTest(raw),n=raw.width*raw.height;
   if(JSON.stringify(a)!==JSON.stringify(b))throw Error('Unstable compile');
   if(JSON.stringify(raw.data)!==JSON.stringify(a.data))throw Error('Tiles changed');
   if(JSON.stringify(raw.events)!==JSON.stringify(a.events.slice(0,raw.events.length)))throw Error('Original events changed');
   if(raw.arenaTable1Prototype)throw Error('Source mutated');
   return{sourceEvents:raw.events.length,technicalEvents:a.events.length,stableCompilations:2,layersUnchanged:true,sourceUntouched:true};
  });
  const results=[];const isolationOnly=process.env.TABLE1_FOCUS==='isolation';
  for(let index=0;index<(isolationOnly?0:c.cases.length);index++){
   const s=c.cases[index];console.log('CASE',s.original);
   assert(await p.evaluate(i=>StonekeepTable1Prototype.at(i),index));
   const result=await p.evaluate(s=>{
    const fail=(v,m)=>{if(!v)throw Error(m);},P=StonekeepTable1Prototype,base=s.blockedCells;
    function move(q){const d=q[0]>$gamePlayer.x?6:q[0]<$gamePlayer.x?4:q[1]>$gamePlayer.y?2:8;$gamePlayer.moveStraight(d);fail($gamePlayer.isMovementSucceeded(),'Native path blocked '+q);for(let i=0;i<100&&$gamePlayer.isMoving();i++)$gamePlayer.updateMove();fail(!$gamePlayer.isMoving(),'Unfinished move');}
    const free=(x,y)=>$gameMap.regionId(x,y)===4&&!$gameMap.eventsXyNt(x,y).some(e=>e.isNormalPriority());
    const approach=[];
    for(const b of base)for(const [dx,dy,d]of [[0,-1,2],[-1,0,6],[1,0,4],[0,1,8]]){
     const at=[b[0]+dx,b[1]+dy];if(base.some(q=>q.join()===at.join()))continue;
     if(!free(...at)){approach.push({from:at,to:b,d,accessible:false,reason:'Existing wall/event; not opened'});continue;}
     $gamePlayer.locate(...at);$gamePlayer.moveStraight(d);fail(!$gamePlayer.isMovementSucceeded(),'Entered base '+b);approach.push({from:at,to:b,d,accessible:true,blocked:true});
    }
    const ring=s.perimeter.filter(q=>free(...q));fail(ring.length>=7,'Too little accessible perimeter');
    const keys=new Set(ring.map(q=>q.join()));const routes=[];
    for(const goal of ring){
     const start=ring[0],q=[start],seen=new Map([[start.join(),null]]);
     for(let i=0;i<q.length&&!seen.has(goal.join());i++)for(const n of [[q[i][0]+1,q[i][1]],[q[i][0]-1,q[i][1]],[q[i][0],q[i][1]+1],[q[i][0],q[i][1]-1]])if(keys.has(n.join())&&!seen.has(n.join())){seen.set(n.join(),q[i]);q.push(n);}
     fail(seen.has(goal.join()),'Disconnected perimeter');const route=[];for(let a=goal;a;a=seen.get(a.join()))route.unshift(a);
     $gamePlayer.locate(...start);route.slice(1).forEach(move);route.slice().reverse().slice(1).forEach(move);routes.push(route);
    }
    const e=$gameMap.event(s.eventIds[0]),sprite=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===e);
    fail(!!sprite,'No table sprite');sprite.update();fail(sprite.patternWidth()===96&&sprite.patternHeight()===96,'Frame mismatch');
    fail(sprite.x===e.screenX()+24&&sprite.y===e.screenY(),'Anchor mismatch');
    for(const id of s.eventIds){const v=$gameMap.event(id),pg=v.page();fail(!v.isThrough()&&v.isNormalPriority()&&pg.list.length===1&&pg.list[0].code===0,'Collider/command contract');}
    return{original:s.original,logical:s.logical,blockedCells:base,approach,routes,renderOffset:[sprite.x-e.screenX(),sprite.y-e.screenY()],frame:[sprite.patternWidth(),sprite.patternHeight()]};
   },s);
   for(const [side,dy,dir]of [['norte',-1,2],['sul',1,8]]){
    const sorting=await p.evaluate(({s,dy,dir})=>{
     $gamePlayer.locate(s.logical[0],s.logical[1]+dy);$gamePlayer.setDirection(dir);$gamePlayer.center(...s.logical);
     const ss=SceneManager._scene._spriteset;ss._characterSprites.forEach(v=>v.update());ss._tilemap._sortChildren();
     const a=ss._characterSprites.find(v=>v._character===$gameMap.event(s.eventIds[0])),b=ss._characterSprites.find(v=>v._character===$gamePlayer);
     return{tableY:a.y,playerY:b.y,tableIndex:ss._tilemap.children.indexOf(a),playerIndex:ss._tilemap.children.indexOf(b)};
    },{s,dy,dir});
    if(dy<0)assert(sorting.playerIndex<sorting.tableIndex);else assert(sorting.playerIndex>sorting.tableIndex);
    result[side]=sorting;await screen('mif'+s.original.join('-')+'-'+side);
   }
   await p.keyboard.press('Enter',{delay:80});await p.waitForTimeout(100);assert.equal(await p.evaluate(()=>$gameMessage.isBusy()),false);assert.equal(await core(),initial);
   results.push(result);
  }
  const gaps=isolationOnly?[]:await p.evaluate(()=>{
   const results=[];for(const x of [122,125]){
    $gamePlayer.locate(x,116);
    for(const d of [2,2,8,8]){$gamePlayer.moveStraight(d);if(!$gamePlayer.isMovementSucceeded())throw Error('Gap blocked');for(let n=0;n<100&&$gamePlayer.isMoving();n++)$gamePlayer.updateMove();}
    results.push({x,y:117,widthTiles:1,roundTrip:true});
   }return results;
  });
  for(const x of (isolationOnly?[]:[122,125])){await p.evaluate(x=>{$gamePlayer.locate(x,117);$gamePlayer.setDirection(2);$gamePlayer.center(123,117);},x);await screen('sequencia-intervalo-'+x);}
  const repairs=[];
  for(const s of (isolationOnly?[c.cases[0]]:c.cases))for(const cell of s.blockedCells){
   assert(await p.evaluate(({c,cell})=>{$gameMap._events.length=c.sourceEventSlots;$gamePlayer.locate(...cell);return StonekeepTable1Prototype.store();},{c,cell}));
   assert(await p.evaluate(()=>StonekeepTable1Prototype.load()));await ready();
   const r=await p.evaluate(()=>({repair:StonekeepTable1Prototype.lastRepair,count:$gameMap.events().filter(e=>e.eventId()>=860).length,normalSave:DataManager.saveGame(19)}));
   assert.deepEqual(r.repair.from,cell);assert.equal(Math.abs(r.repair.to[0]-cell[0])+Math.abs(r.repair.to[1]-cell[1]),1);assert.equal(r.count,10);assert.equal(r.normalSave,false);assert.equal(await core(),initial);repairs.push(r);
  }
  assert(await p.evaluate(()=>StonekeepTable1Prototype.reenter()));await ready();assert.equal(await p.evaluate(()=>$gameMap.events().filter(e=>e.eventId()>=860).length),10);
  console.log('LEAVE after RAM checks');await p.evaluate(()=>StonekeepTable1Prototype.leave());
  try{await title();}catch(e){console.log('LEAVE DIAGNOSTIC',await p.evaluate(()=>({scene:SceneManager._scene?.constructor?.name,next:SceneManager._nextScene?.constructor?.name,lab:ArenaContinuation.labActive(),proto:StonekeepTable1Prototype.active(),window:SceneManager._scene?._commandWindow?{open:SceneManager._scene._commandWindow.openness,active:SceneManager._scene._commandWindow.active}:null,started:SceneManager.isCurrentSceneStarted(),error:document.getElementById('ErrorPrinter')?.textContent})));throw e;}
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);
  await p.evaluate(()=>DataManager.loadMapData(15));await p.waitForFunction(()=>$dataMap&&$dataMap.width===274);
  assert.equal(await p.evaluate(()=>!!$dataMap.arenaTable1Prototype),false);assert.equal(await p.evaluate(()=>$dataMap.events.length),860);
  assert.equal(await p.evaluate(()=>JSON.stringify({...localStorage})),initialStorage);
  disabled=createServer({debugDisabled:true});await new Promise(r=>disabled.listen(0,'127.0.0.1',r));const off=await browser.newContext(),q=await off.newPage();
  await q.goto('http://127.0.0.1:'+disabled.address().port+'/');await q.waitForFunction(()=>window.StonekeepTable1Prototype&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  assert.equal(await q.evaluate(()=>StonekeepTable1Prototype.start()),false);assert.equal(await q.evaluate(()=>SceneManager._scene._commandWindow._list.some(c=>c.symbol==='arenaDebugHub')),false);
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  const result={focus:isolationOnly?'isolation':'combined',approved,assetSha256:hash(c.approvedAsset),browser:browser.version(),compilation,results,gaps,repairs,reentryCount:10,normalSavingBlocked:true,persistentStorageUntouched:true,titleDiscard:true,debugDisabledEntryRefused:true,errors,missing,limits:'Controlled RAM fixtures and native accelerated local moves; no32table distribution, original movement observation, live campaign/save format change, or owner manual contract approval.'};
  result.captureSha256=isolationOnly?{}:Object.fromEntries(fs.readdirSync(out).filter(f=>f.endsWith('.png')).map(f=>[f,hash(path.relative(root,path.join(out,f)))]));
  fs.writeFileSync(path.join(out,isolationOnly?'resultado-isolamento.json':'resultado.json'),JSON.stringify(result,null,2)+'\n');
  await context.close();await off.close();console.log(isolationOnly?'PASS TABLE1 isolation focus':'PASS TABLE1 prototype: five cases, two solid cells each, gaps, sort/anchor, ten-cell RAM hydration/repair, reentry and isolation');
 }finally{if(browser)await browser.close();for(const s of [server,disabled])if(s){s.closeAllConnections();await new Promise(r=>s.close(r));}}
})().catch(e=>{console.error(e);process.exitCode=1;});
