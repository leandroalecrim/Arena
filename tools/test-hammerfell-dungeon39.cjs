// Optional Hammerfell pilot: source fidelity, isolation, native traversal, doors, contact and RAM resume.
// Own server on a free port and a disposable browser profile; never touches port 8774.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),cp=require('node:child_process'),assert=require('node:assert/strict');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const R=path.resolve(__dirname,'..'),OUT=process.env.ARENA_EVIDENCE_DIR||path.join(R,'doc/evidencias/hammerfell39-mage-integracao/isolamento'),BASE=process.env.ARENA_TEST_BASE||'2fca833fffcb0307e1255501bbfe9fe36c6330cc',MAP=26;
const raw=f=>fs.readFileSync(path.join(R,f)),read=f=>JSON.parse(raw(f)),git=(...a)=>cp.execFileSync('git',a,{cwd:R,maxBuffer:60e6,encoding:'utf8'}),old=f=>JSON.parse(git('show',BASE+':'+f)),checks=[];
const FILES=['data/Map026.json','data/ArenaHammerfellDungeon39.json','data/MapInfos.json'];

// Two stable rebuilds.
const frozen=FILES.map(raw);for(let i=0;i<2;i++){cp.execFileSync(process.execPath,['tools/build-hammerfell-dungeon39.cjs'],{cwd:R});FILES.forEach((f,k)=>assert.equal(raw(f).toString().replace(/\r/g,''),frozen[k].toString().replace(/\r/g,''),f+' reconstrução '+(i+1)));}
checks.push('duas reconstruções idênticas');

// Shared records: only additions after the recorded origin commit.
const infos=read('data/MapInfos.json'),infos0=old('data/MapInfos.json');assert.deepEqual(infos.slice(0,infos0.length),infos0);
const list=s=>JSON.parse(s.slice(s.indexOf('['),s.lastIndexOf(']')+1)),priorPlugins=list(git('show',BASE+':js/plugins.js'));
const integratedBase=priorPlugins.some(p=>p.name==='Arena_HammerfellDungeon39');
assert.deepEqual(list(raw('js/plugins.js').toString()).filter(p=>integratedBase||p.name!=='Arena_HammerfellDungeon39'),priorPlugins);
const changed=git('diff','--name-only',BASE).trim().split('\n').filter(Boolean),runtime=changed.filter(f=>/^(data|js|img|audio|fonts|index)/.test(f)&&!/Map026|HammerfellDungeon39/.test(f)).sort();
if(integratedBase){
 const allowed=['data/ArenaBattle.json','data/ArenaBattleMotion.json','data/ArenaBattleUI.json','data/ArenaLoot.json','data/ArenaPursuit.json','data/Enemies.json','data/Troops.json','img/characters/$Arena_mage_walk_v01.png','img/enemies/Arena_Combat_mage_v01.png','js/plugins/Arena_BattleMotion.js','js/plugins/Arena_BattleUI.js'];
 assert(runtime.every(f=>allowed.includes(f)),runtime.join('\n'));
 const priorMap=old('data/Map026.json');assert.deepEqual(read('data/Map026.json').events.slice(0,priorMap.events.length),priorMap.events);
 assert.deepEqual(read('data/Map026.json').data,priorMap.data);
}else assert.deepEqual(runtime,['data/MapInfos.json','js/plugins.js']);
checks.push('registros anteriores, ordem dos plugins, geometria e IDs preexistentes preservados');

// Cell-by-cell comparison, written independently from the generator.
const s=read('doc/mapas/HAMMERFELL_DUNGEON39_SOURCE.json'),map=read('data/Map026.json'),config=read('data/ArenaHammerfellDungeon39.json'),n=map.width*map.height;
assert.deepEqual([map.width,map.height],[196,100]);let open=0;
for(let y=0;y<32;y++)for(let x=0;x<64;x++){
 const m=parseInt(s.MAP1[y].split(' ')[x],16),f=parseInt(s.FLOR[y].split(' ')[x],16)>>8,stair=x===42&&y===10;
 const expected=stair?1:m===0?(f===13?5:4):(m>>12)===8?4:(m>>12)===11?6:1;if(expected!==1)open++;
 for(let dy=0;dy<3;dy++)for(let dx=0;dx<3;dx++)assert.equal(map.data[5*n+(2+y*3+dy)*196+2+(63-x)*3+dx],expected,'célula '+x+','+y);
}
assert.equal(open,1008);assert.equal(config.doors.length,14);assert.equal(config.props.length,11);assert.equal(config.encounters.entries.length,9);assert.deepEqual([config.treasures,config.restPoints],[[],[]]);
assert(!JSON.stringify(read('data/ArenaRecovery.json')).includes('hammerfell39')&&!raw('data/ArenaWorldMap.json').includes('hammerfell39')&&!raw('data/ArenaCampaign.json').includes('hammerfell39'));
checks.push('2048 células MIF correspondem à grade 3×3; 1008 abertas; sem vínculo com campanha, mapa mundial ou descanso');

const types={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.png':'image/png','.ttf':'font/ttf','.ogg':'audio/ogg','.m4a':'audio/mp4'};
const server=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(new URL(q.url,'http://x').pathname).replace(/\/$/,'/index.html'));if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream','Cache-Control':'no-store'});fs.createReadStream(f).pipe(r);});
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
  const p=await(await browser.newContext({viewport:{width:1100,height:850}})).newPage(),errors=[],missing=[];p.setDefaultTimeout(30000);p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400&&!r.url().includes('__arena_dev')&&!r.url().endsWith('favicon.ico'))missing.push(r.url());});
  // Counts advances, since Graphics.frameCount restarts with new game objects.
  const frames=k=>p.evaluate(k=>new Promise((r,no)=>{let left=k,last=Graphics.frameCount;(function f(){if(SceneManager._stopped)return no(Error('jogo parado: '+document.getElementById('ErrorPrinter').innerText));if(Graphics.frameCount!==last){last=Graphics.frameCount;left--;}left>0?requestAnimationFrame(f):r();})();}),k);
  const key=async k=>{await p.keyboard.down(k);await frames(3);await p.keyboard.up(k);await frames(3);};
  const ready=()=>p.waitForFunction(id=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gameMap.mapId()===id&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove()&&ImageManager.isReady()&&SceneManager._scene._fadeDuration===0&&!$gameTemp._arenaNarrativeFence,MAP);
  const title=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow&&SceneManager._scene._commandWindow.isOpenAndActive());
  const shot=async name=>{await frames(8);await p.locator('#GameCanvas').screenshot({path:path.join(OUT,name+'.png')});};
  const storage=()=>p.evaluate(()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage[k]])));
  const lock=on=>p.evaluate(on=>{$gameTemp._arenaEncounterLock=on?{id:'controlled-test-only'}:null;},on);
  const place=(x,y,d)=>p.evaluate(([x,y,d])=>{$gamePlayer.locate(x,y);$gamePlayer.center(x,y);$gamePlayer.setDirection(d);$gamePlayer.refreshBushDepth();},[x,y,d]);
  const pos=()=>p.evaluate(()=>[$gamePlayer.x,$gamePlayer.y]);
  const arrow={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'},walk=async d=>{await key(arrow[d]);await p.waitForFunction(()=>!$gamePlayer.isMoving());};

  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();
  // Controlled current-format campaign fixture, not an archived historical save.
  const campaignReady=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gameMap.mapId()===8&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove());
  const campaignState=()=>p.evaluate(()=>({persistent:ArenaPersistence.snapshot(),loot:ArenaLoot.snapshot(),narrative:ArenaNarrative.state(),map:$gameMap.mapId(),position:[$gamePlayer.x,$gamePlayer.y,$gamePlayer.direction()],items:$gameParty._items,weapons:$gameParty._weapons,armors:$gameParty._armors,gold:$gameParty.gold(),actor:{level:$gameActors.actor(1).level,hp:$gameActors.actor(1).hp,mp:$gameActors.actor(1).mp,exp:$gameActors.actor(1).currentExp()},switches:$gameSelfSwitches._data}));
  await p.evaluate(()=>{
   DataManager.setupNewGame();ArenaCharacterCreation.confirmCurrent({name:'Campanha isolada D39',raceId:'breton',genderId:'female'});
   MVStateStore.replace('arenaNarrative',{mode:'campaign',phase:'dungeon',section:0,word:0,history:[]});ArenaQuests.begin();
   $gameParty.gainGold(37);$gameParty.gainItem($dataItems[2],2);
   $gamePlayer.reserveTransfer($arenaDungeon.mapId,$arenaDungeon.start[0],$arenaDungeon.start[1],2,0);SceneManager.goto(Scene_Map);
  });await campaignReady();
  const campaign=await campaignState();assert.equal(await p.evaluate(()=>{if(ArenaContinuation.labActive()||ArenaHammerfellDungeon39.active())return false;$gameSystem.onBeforeSave();return DataManager.saveGame(7);}),true);
  assert.equal(await p.evaluate(()=>ArenaCampaignConfig.forMap(26).ok||ArenaCampaignConfig.encounters('optional.hammerfell39').ok),false);
  await p.evaluate(()=>{SceneManager.clearStack();SceneManager.goto(Scene_Title);});await title();
  async function resumeCampaign(){
   await p.evaluate(()=>SceneManager._scene._commandWindow.selectSymbol('continue'));await key('Enter');
   await p.waitForFunction(()=>SceneManager._scene instanceof Scene_Load&&SceneManager._scene._listWindow&&SceneManager._scene._listWindow.isOpenAndActive());
   await p.evaluate(()=>SceneManager._scene._listWindow.select(6));await key('Enter');await campaignReady();
   assert.deepEqual(await campaignState(),campaign);assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()||ArenaHammerfellDungeon39.active()),false);
  }
  await resumeCampaign();await p.evaluate(()=>{SceneManager.clearStack();SceneManager.goto(Scene_Title);});await title();
  const stored=await storage();checks.push('campanha controlada atual: salvar e retomar slot isolado antes do piloto; adaptadores inativos fora dele');
  await p.evaluate(()=>SceneManager._scene._commandWindow.selectSymbol('arenaDebugHub'));await key('Enter');
  await p.waitForFunction(()=>SceneManager._scene._entries&&SceneManager._scene._categories&&SceneManager._scene._active);await frames(30);
  await p.evaluate(()=>{const s=SceneManager._scene;s._categories.select(2);s.changeCategory();s.focusEntries();const i=s._entries._list.findIndex(e=>e.symbol==='arenaHammerfellDungeon39');if(i<0)throw Error('entrada ausente no hub');s._entries.select(i);});
  await shot('01-acesso-debug');await key('Enter');await ready();assert.deepEqual(await pos(),[config.entry.x,config.entry.y]);await shot('02-entrada');
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()&&!$gameSystem.isSaveEnabled()&&!DataManager.saveGame(1)&&!DataManager.saveGameWithoutRescue(1)&&!DataManager.saveGlobalInfo([])&&!StorageManager.save(1,'x')&&!DataManager.loadGame(7)),true);
  assert.equal(await storage(),stored);
  const progress=()=>p.evaluate(()=>JSON.stringify([ArenaPersistence.snapshot().quests,$gameParty._items,$gameParty._weapons,$gameParty._armors,$gameParty.gold()])),before=await progress();
  checks.push('entrada pelo Debug Hub com teclado; salvamento normal bloqueado');

  // Whole map composed from the same loaded atlases (evidence only).
  const overview=await p.evaluate(async()=>{const T=14,c=document.createElement('canvas'),m=$dataMap,g=c.getContext('2d'),names=$gameMap.tileset().tilesetNames;c.width=m.width*T;c.height=m.height*T;
   const img=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=src;}),sheets=await Promise.all(names.map(v=>v?img('img/tilesets/'+v+'.png'):null));
   const tile=(t,x,y)=>{if(!t)return;if(t>=2048){g.drawImage(sheets[0],0,96,48,48,x*T,y*T,T,T);return;}const k=5+(t>>8),sx=((t>>7&1)*8+t%8)*48,sy=(t%256>>3)%16*48;g.drawImage(sheets[k],sx,sy,48,48,x*T,y*T,T,T);};
   for(let z=0;z<4;z++)for(let y=0;y<m.height;y++)for(let x=0;x<m.width;x++)tile(m.data[(z*m.height+y)*m.width+x],x,y);
   for(const e of $gameMap.events()){if(e.tileId())tile(e.tileId(),e.x,e.y);}
   for(const e of $gameMap.events().sort((a,b)=>a.y-b.y)){const f=e.characterName();if(!f)continue;const i=await img('img/characters/'+encodeURIComponent(f)+'.png'),w=i.width/3,h=i.height/4,k=T/48;g.drawImage(i,e.pattern()*w,(e.direction()-2)/2*h,w,h,(e.x+.5)*T-w*k/2,(e.y+1)*T-h*k,w*k,h*k);}
   $arenaHammerfellDungeon39.placeholders.forEach(q=>{const e=$gameMap.event(q.eventId);g.fillStyle='#d8b45a';g.fillRect(e.x*T-8,e.y*T-2,T+16,T+2);g.fillStyle='#000';g.font='10px sans-serif';g.textAlign='center';g.fillText(q.label,(e.x+.5)*T,e.y*T+10);});
   return c.toDataURL('image/png').split(',')[1];});
  fs.writeFileSync(path.join(OUT,'00-visao-geral.png'),Buffer.from(overview,'base64'));

  // Native passability with doors open: every edge usable both ways, every free tile reached.
  await lock(true);
  const flood=await p.evaluate(()=>{const c=$arenaHammerfellDungeon39,key=(x,y)=>y*$gameMap.width()+x;c.doors.forEach(d=>d.eventIds.forEach(i=>$gameSelfSwitches.setValue([c.mapId,i,'A'],true)));$gameMap.refresh();
   const enemies=c.encounters.entries.map(e=>$gameMap.event(e.eventId));enemies.forEach(e=>e.setThrough(true));
   const seen=new Set([key($gamePlayer.x,$gamePlayer.y)]),q=[[$gamePlayer.x,$gamePlayer.y]];let oneWay=0;
   for(let i=0;i<q.length;i++)for(const d of[2,4,6,8]){const[x,y]=q[i];if(!$gamePlayer.canPass(x,y,d))continue;const a=$gameMap.xWithDirection(x,d),b=$gameMap.yWithDirection(y,d);if(!$gamePlayer.canPass(a,b,10-d))oneWay++;if(!seen.has(key(a,b))){seen.add(key(a,b));q.push([a,b]);}}
   let open=0;for(let y=0;y<$gameMap.height();y++)for(let x=0;x<$gameMap.width();x++)if($gameMap.regionId(x,y)!==1)open++;
   enemies.forEach(e=>e.setThrough(false));c.doors.forEach(d=>d.eventIds.forEach(i=>$gameSelfSwitches.setValue([c.mapId,i,'A'],false)));$gameMap.refresh();return{reached:seen.size,open,oneWay,solidProps:c.props.filter(v=>v.collision==='solid').length};});
  assert.equal(flood.oneWay,0);assert.equal(flood.reached,flood.open-flood.solidProps);checks.push('ida e volta nativas: '+flood.reached+'/'+flood.open+' tiles (diferença = '+flood.solidProps+' bases sólidas)');

  // All doors, both sides, by keyboard: closed blocks, opens, crossing, closing.
  for(const d of config.doors){const[cx,cy]=d.center,ew=d.axis==='east-west';
   for(const side of[-1,1]){const dir=ew?(side<0?6:4):(side<0?2:8),at=ew?[cx+2*side,cy]:[cx,cy+2*side],far=ew?[cx-2*side,cy]:[cx,cy-2*side];
    await place(...at,dir);await frames(2);
    const isOpen=v=>p.waitForFunction(([i,v])=>$gameSelfSwitches.value([26,i,'A'])===v&&!Object.keys($gameMap._arenaDoorTransitions||{}).length&&!$gameMap.isEventRunning(),[d.eventIds[0],v]);
    assert.equal(await p.evaluate(([x,y,dir])=>{let a=x,b=y;for(let i=0;i<3;i++){if(!$gamePlayer.canPass(a,b,dir))return true;a=$gameMap.xWithDirection(a,dir);b=$gameMap.yWithDirection(b,dir);}return false;},[...at,dir]),true,d.id+' fechada bloqueia');
    const photo=side<0&&{'hammerfell39.door.mif26.9':'porta-metal-ns','hammerfell39.door.mif28.16':'porta-metal-lo','hammerfell39.door.mif44.26':'porta-parede-ns','hammerfell39.door.mif45.23':'porta-parede-lo'}[d.id];
    if(photo)await shot('03-'+photo+'-fechada');
    await key('Enter');await isOpen(true);if(photo)await shot('03-'+photo+'-aberta');
    for(let i=0;i<4;i++)await walk(dir);assert.deepEqual(await pos(),far,d.id+' travessia');
    await place(...far,10-dir);await key('Enter');await isOpen(false);
   }}
  checks.push('14 portas: bloqueio, abertura, travessia e fechamento pelos dois lados');

  // Water, props and placeholders.
  await place(...config.points[1].position,2);await frames(4);assert.equal(await p.evaluate(()=>ArenaDungeon.isSwimming()),true);await shot('04-salao-agua');
  for(const v of config.props){const at=v.origin;assert.equal(await p.evaluate(([x,y])=>$gamePlayer.canPass(x-1,y,6),at),v.collision!=='solid',v.id);}
  const column=config.props.find(v=>v.resource==='NCOLUMN1.IMG');await place(column.origin[0]+2,column.origin[1],4);await shot('05-marcador-coluna');
  const brazier=config.props.find(v=>v.resource==='BRAZIER.DFA');await place(brazier.origin[0]+1,brazier.origin[1]+1,8);await shot('06-braseiro');
  const hatch=config.pending.floorHatch.cells[0];await place(3+(63-hatch[0])*3,3+hatch[1]*3,2);await shot('07-piso-alcapao-marcador');
  await place(...config.points[6].position,2);await shot('08-ala-nordeste');

  // RAM store/load with door, position and inventory restored.
  const door=config.doors.find(d=>d.id==='hammerfell39.door.mif26.9');
  await place(door.center[0],door.center[1]+2,8);await key('Enter');await p.waitForFunction(i=>$gameSelfSwitches.value([26,i,'A']),door.eventIds[0]);
  await key('Escape');await p.waitForFunction(()=>SceneManager._scene instanceof Scene_Menu&&SceneManager._scene._commandWindow.active);await frames(20);
  assert.equal(await p.evaluate(()=>{const w=SceneManager._scene._commandWindow;w.selectSymbol('arenaHammerfellDungeon39');return w.currentSymbol();}),'arenaHammerfellDungeon39');await shot('09-menu');
  const menuCommand=async(symbol)=>{await p.evaluate(()=>SceneManager._scene._commandWindow.processOk());await p.waitForFunction(()=>SceneManager._scene._commands&&SceneManager._scene._commands.isOpenAndActive());await frames(20);await p.evaluate(v=>SceneManager._scene._commands.selectSymbol(v),symbol);};
  await menuCommand('store');await shot('10-pontos-ram');await key('Enter');await ready();const saved=await pos();
  await p.evaluate(i=>{ArenaDungeon.setDoor('hammerfell39.door.mif26.9',false);$gameParty.gainGold(99);},0);await place(...config.points[0].position,2);
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.load()),true);await ready();assert.deepEqual(await pos(),saved);assert.equal(await p.evaluate(i=>$gameSelfSwitches.value([26,i,'A']),door.eventIds[0]),true);assert.equal(await progress(),before);
  checks.push('RAM restaura posição, porta e inventário');

  // Representative contacts: one entry per species, through the existing battle pipeline.
  for(const enemyId of[1,2]){const e=config.encounters.entries.find(v=>v.enemyId===enemyId);await lock(true);
   const at=await p.evaluate(id=>{const e=$gameMap.event(id),d=[2,4,6,8].find(d=>{const x=$gameMap.xWithDirection(e.x,d),y=$gameMap.yWithDirection(e.y,d);return $gameMap.regionId(x,y)===4&&!$gameMap.eventsXyNt(x,y).some(o=>o.isNormalPriority());});return[$gameMap.xWithDirection(e.x,d),$gameMap.yWithDirection(e.y,d),10-d];},e.eventId);
   await place(...at);await shot('11-encontro-'+(enemyId===1?'rato':'goblin'));await lock(false);await p.keyboard.down(arrow[at[2]]);await p.waitForFunction(()=>$gameParty.inBattle()&&SceneManager._scene instanceof Scene_Battle&&SceneManager._sceneStarted);await p.keyboard.up(arrow[at[2]]);
   const ids=await p.evaluate(()=>$gameTroop.members().map(m=>m.enemyId()));assert(ids.includes(enemyId));
   await p.waitForFunction(()=>ImageManager.isReady()&&!SceneManager._scene.isBusy());if(enemyId===2)await shot('12-combate-goblin');
   const origins=await p.evaluate(()=>{const ids=$gameTroop.members().map(m=>m._arenaEncounterOrigin.id);$gameTroop.members().forEach(m=>{m.setHp(0);m.addState(m.deathStateId());m.performCollapse();});BattleManager.processVictory();return ids;});
   for(let i=0;i<60&&await p.evaluate(()=>!(SceneManager._scene instanceof Scene_Map));i++){await key('Enter');await frames(15);}
   await ready();assert.equal(await p.evaluate(ids=>ids.every(id=>ArenaPersistence.snapshot().enemies[id].defeated),origins),true);assert.equal(await p.evaluate(id=>$gameMap.event(id)._erased,e.eventId),true);}
  assert.equal(await p.evaluate(()=>JSON.stringify(ArenaPersistence.snapshot().quests)),JSON.stringify(JSON.parse(before)[0]));
  checks.push('contato e vitória de rato e goblin; derrota registrada só na sessão; quests iguais');
  const victoryState=()=>p.evaluate(()=>JSON.stringify({enemies:ArenaPersistence.snapshot().enemies,loot:ArenaLoot.snapshot(),gold:$gameParty.gold(),items:$gameParty._items})),victory=await victoryState();
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()),true);await p.evaluate(()=>$gameParty.gainGold(11));
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.load()),true);await ready();assert.equal(await victoryState(),victory);
  checks.push('RAM após vitória preserva derrotas e recibos de loot sem nova concessão');

  // Exit: cancel keeps exploring, confirm discards the session. Stored slots stay byte-identical.
  await lock(true);await place(config.entry.x,config.entry.y-1,8);await key('Enter');await p.waitForFunction(()=>$gameMessage.isChoice()&&SceneManager._scene._messageWindow._choiceWindow.active);await frames(20);await shot('13-saida');await key('Escape');await ready();
  await lock(true);await place(config.entry.x,config.entry.y-1,8);await key('Enter');await p.waitForFunction(()=>$gameMessage.isChoice()&&SceneManager._scene._messageWindow._choiceWindow.active);await frames(20);await key('ArrowDown');await key('Enter');await title();
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);assert.equal(await storage(),stored);assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  checks.push('saída com cancelamento; armazenamento do navegador idêntico; sem erro de página ou recurso ausente');
  await resumeCampaign();assert.equal(await storage(),stored);
  checks.push('retomada da mesma campanha após sair: posição, identidade, recursos, inventário, quests e loot preservados; bytes persistentes iguais');
  await p.evaluate(()=>{SceneManager.clearStack();SceneManager.goto(Scene_Title);});await title();
  // Re-enter through the same hub; defeated specimens and RAM memory must be discarded.
  await p.evaluate(()=>SceneManager._scene._commandWindow.selectSymbol('arenaDebugHub'));await key('Enter');
  await p.waitForFunction(()=>SceneManager._scene._entries&&SceneManager._scene._categories&&SceneManager._scene._active);await frames(30);
  await p.evaluate(()=>{const s=SceneManager._scene;s._categories.select(2);s.changeCategory();s.focusEntries();s._entries.select(s._entries._list.findIndex(e=>e.symbol==='arenaHammerfellDungeon39'));});await p.waitForFunction(()=>SceneManager._scene._entries?.isOpenAndActive()&&!SceneManager._scene._awaitNeutral);await key('Enter');await ready();
  assert.equal(await progress(),before);assert.equal(await p.evaluate(()=>ArenaContinuation.memoryLoad()),false);
  assert.equal(await p.evaluate(()=>$arenaHammerfellDungeon39.encounters.entries.every(e=>!$gameMap.event(e.eventId)._erased)),true);
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()),true);await p.evaluate(()=>$gameParty.gainGold(100));
  await p.reload();await title();assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()||ArenaHammerfellDungeon39.load()),false);assert.equal(await storage(),stored);
  await resumeCampaign();assert.equal(await storage(),stored);checks.push('reinício do piloto recria nove encontros e descarta RAM/ganhos; F5 descarta sessão; campanha retoma sem alteração');
  // Player profile: intercept only its existing debug setting, no disk mutation.
  const publicContext=await browser.newContext({viewport:{width:1100,height:850}}),publicPage=await publicContext.newPage();
  publicPage.on('pageerror',e=>errors.push(e.message));publicPage.on('response',r=>{if(r.status()>=400&&!r.url().includes('__arena_dev')&&!r.url().endsWith('favicon.ico'))missing.push(r.url());});
  await publicPage.route('**/data/ArenaDebugHub.json',async route=>{const data=JSON.parse(raw('data/ArenaDebugHub.json'));data.enabled=false;await route.fulfill({json:data});});
  await publicPage.goto('http://127.0.0.1:'+server.address().port+'/');
  await publicPage.waitForFunction(()=>SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow&&SceneManager._scene._commandWindow.isOpenAndActive());
  assert.deepEqual(await publicPage.evaluate(()=>SceneManager._scene._commandWindow._list.map(e=>e.symbol)),read('data/ArenaDebugHub.json').normalTitleSymbols);
  assert.equal(await publicPage.evaluate(()=>!ArenaDebugHub.enabled()&&!ArenaHammerfellDungeon39.start()&&!ArenaContinuation.labActive()&&!SceneManager._scene._commandWindow._handlers.arenaHammerfellDungeon39),true);
  await publicContext.close();assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);checks.push('debug desabilitado: título só com comandos normais, nenhum acesso ao piloto; nenhum erro ou recurso ausente');
  fs.writeFileSync(path.join(OUT,'resultado.json'),JSON.stringify({base:BASE,browser:browser.version(),checks,errors,missing,fixture:{kind:'Controlled current-format campaign fixture',historicalSave:false,personalSavesUsed:false},isolation:{server:'127.0.0.1 ephemeral test port',browserContext:'disposable',persistentStorageBeforeAfterEqual:true},limits:'Automação não equivale à avaliação visual, de navegação ou de balanceamento do responsável.'},null,2)+'\n');console.log(checks.join('\n'));
 }catch(e){
  fs.writeFileSync(path.join(OUT,'falha.json'),JSON.stringify({base:BASE,checks,error:String(e),scope:'Automação focal interrompida; não equivale a aprovação completa'},null,2)+'\n');throw e;
 }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exit(1);});
