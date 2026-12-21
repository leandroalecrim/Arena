// Focused check of the STAIRUP sample: data diff, two rebuilds, before/after captures, exit dialog.
// Own ephemeral server and disposable browser contexts; never touches port 8774.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),cp=require('node:child_process'),assert=require('node:assert/strict');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const R=path.resolve(__dirname,'..'),OUT=process.env.ARENA_EVIDENCE_DIR||path.join(R,'doc/evidencias/hammerfell39-stairup'),BASE=process.env.ARENA_TEST_BASE||'5664fde03cf5bf9334fd175becf820e4d3b22363';
const ASSET='!$Arena_Hammerfell39_StairUp_V01',OLD='!$Arena_Fang_ExitFace_V01',DATA=['data/Map026.json','data/ArenaHammerfellDungeon39.json','data/MapInfos.json','data/Tilesets.json'],checks=[];
const raw=f=>fs.readFileSync(path.join(R,f)),text=f=>raw(f).toString().replace(/\r/g,''),old=f=>cp.execFileSync('git',['show',BASE+':'+f],{cwd:R,maxBuffer:60e6}),copy=v=>JSON.parse(JSON.stringify(v));
fs.mkdirSync(OUT,{recursive:true});

const frozen=DATA.map(text);for(let i=0;i<2;i++){cp.execFileSync(process.execPath,['tools/build-hammerfell-dungeon39.cjs'],{cwd:R});DATA.forEach((f,k)=>assert.equal(text(f),frozen[k],f));}
checks.push('duas reconstruções idênticas');
const map=JSON.parse(raw(DATA[0])),config=JSON.parse(raw(DATA[1])),exits=map.events.filter(e=>e&&e.note==='hammerfell39.exit'),stair=exits.find(e=>e.pages[0].image.characterName),[cx,cy]=[stair.x,stair.y];
{const m=JSON.parse(old(DATA[0])),e=m.events[stair.id];assert.equal(e.pages[0].image.characterName,OLD);e.pages[0].image.characterName=ASSET;assert.deepEqual(map,m);
 for(let i=1;i<4;i++)assert.equal(text(DATA[i]),old(DATA[i]).toString().replace(/\r/g,''),DATA[i]);
 assert.deepEqual(exits.map(e=>[e.x,e.y,e.pages[0].priorityType,e.pages[0].through,e.pages[0].trigger,e.pages[0].list[0].parameters[0]]),[[cx,cy,1,true,0,'ArenaHammerfellDungeon39.exit();'],[cx-1,cy,1,true,0,'ArenaHammerfellDungeon39.exit();'],[cx+1,cy,1,true,0,'ArenaHammerfellDungeon39.exit();']]);
 assert.deepEqual([cx,cy],[config.entry.x,config.entry.y-2]);}
checks.push('diff restrito à imagem do evento da escada; posição, área de interação de 3 tiles, prioridade, passagem, script de saída, tiles, regiões e demais eventos iguais; configuração, MapInfos e Tilesets intactos');

const types={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'};
const serve=before=>new Promise(ok=>{const s=http.createServer((q,r)=>{const n=decodeURIComponent(new URL(q.url,'http://x').pathname).replace(/^\//,'')||'index.html',f=path.join(R,n);
 if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}
 r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(before&&DATA.includes(n)?old(n):fs.readFileSync(f));}).listen(0,'127.0.0.1',()=>ok(s));});
const VIEWS=[['aproximacao',0,4,8],['entrada',0,1,8],['lado',-1,1,8]];
async function run(browser,before){
 const server=await serve(before),context=await browser.newContext({viewport:{width:816,height:624}}),p=await context.newPage(),errors=[],missing=[];p.setDefaultTimeout(30000);
 p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400&&!r.url().includes('__arena_dev')&&!r.url().endsWith('favicon.ico'))missing.push(r.url());});
 const title=()=>p.waitForFunction(()=>window.SceneManager&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow&&SceneManager._scene._commandWindow.isOpenAndActive());
 const ready=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&$gameMap.mapId()===26&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove()&&ImageManager.isReady());
 const frames=k=>p.evaluate(k=>new Promise((ok,no)=>{let left=k,last=Graphics.frameCount;(function f(){if(SceneManager._stopped)return no(Error('jogo parado'));if(Graphics.frameCount!==last){last=Graphics.frameCount;left--;}left>0?requestAnimationFrame(f):ok();})();}),k);
 const key=async k=>{await p.keyboard.down(k);await frames(4);await p.keyboard.up(k);await frames(3);};
 const storage=()=>p.evaluate(()=>JSON.stringify(Object.entries(localStorage).sort()));
 const place=async(x,y,d)=>{await p.evaluate(([x,y,d])=>{$gamePlayer.locate(x,y);$gamePlayer.setDirection(d);},[x,y,d]);await frames(6);};
 const pos=()=>p.evaluate(()=>[$gamePlayer.x,$gamePlayer.y]);
 try{
  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();const stored=await storage();
  await p.evaluate(()=>SceneManager._scene._commandWindow.selectSymbol('arenaDebugHub'));await key('Enter');
  await p.waitForFunction(()=>SceneManager._scene._entries&&SceneManager._scene._categories&&SceneManager._scene._active);await frames(20);
  await p.evaluate(()=>{const s=SceneManager._scene;s._categories.select(2);s.changeCategory();s.focusEntries();s._entries.select(s._entries._list.findIndex(e=>e.symbol==='arenaHammerfellDungeon39'));});
  await p.waitForFunction(()=>SceneManager._scene._entries.isOpenAndActive()&&!SceneManager._scene._awaitNeutral);await key('Enter');await ready();
  // Sample enemies stay still only so that contact does not interrupt this visual check.
  await p.evaluate(()=>{$gameMap.events().forEach(e=>{if(/^ArenaEncounter/.test(e.event().note))e.setPosition(0,0);});});
  for(const[n,dx,dy,d]of VIEWS){await place(cx+dx,cy+dy,d);await p.locator('#GameCanvas').first().screenshot({path:path.join(OUT,(before?'antes':'depois')+'-'+n+'.png')}).catch(async()=>p.screenshot({path:path.join(OUT,(before?'antes':'depois')+'-'+n+'.png')}));}
  if(before)return;
  // Passage unchanged: the stair cell blocks, the entrance tile does not.
  const arrow={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'},step=async d=>{await key(arrow[d]);await p.waitForFunction(()=>!$gamePlayer.isMoving());await frames(2);};
  for(const dx of[-1,0,1]){await place(cx+dx,cy+1,8);await step(8);assert.deepEqual(await pos(),[cx+dx,cy+1]);}
  const z=await p.evaluate(([id,x,y])=>{const s=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gameMap.event(id)),q=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gamePlayer);
   $gamePlayer.locate(x,y+1);SceneManager._scene._spriteset.updateTilemap();q.update();s.update();const b=s.getBounds(),c=q.getBounds();
   return{front:Math.sign((q.z-s.z)||(q.y-s.y)),frame:[s._frame.width,s._frame.height],foot:[s.x-$gameMap.event(id).screenX(),s.y-$gameMap.event(id).screenY()],overlap:Math.max(0,Math.min(b.bottom,c.bottom)-Math.max(b.top,c.top))};},[stair.id,cx,cy]);
  assert.deepEqual({...z,overlap:z.overlap<=24},{front:1,frame:[144,144],foot:[0,0],overlap:true});
  checks.push('passagem igual: célula da escada bloqueia pelos três tiles de entrada; personagem no tile de entrada desenhado à frente da face, cabeça sobrepondo só '+z.overlap+' px da base do vão, como com o marcador anterior; âncora no tile do evento (quadro 144×144, face 144×96)');
  // Exit dialog from the three interaction tiles: cancel keeps the session, confirm returns to the title.
  const choice=()=>p.waitForFunction(()=>$gameMessage.isChoice()&&SceneManager._scene._messageWindow._choiceWindow.active);
  for(const dx of[-1,0,1]){await place(cx+dx,cy+1,8);await key('Enter');await choice();await frames(10);if(dx===0)await p.locator('#GameCanvas').first().screenshot({path:path.join(OUT,'depois-dialogo.png')});await key('Escape');await ready();assert.equal(await p.evaluate(()=>$gameMap.mapId()===26&&ArenaContinuation.labActive()),true);}
  const stored0=await storage();
  checks.push('diálogo de saída aberto pelos três tiles; cancelar mantém mapa e sessão');
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()&&ArenaHammerfellDungeon39.load()),true);await ready();assert.equal(await p.evaluate(id=>$gameMap.event(id).characterName(),stair.id),ASSET);
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()&&!$gameSystem.isSaveEnabled()&&!DataManager.saveGame(1)&&!StorageManager.save(1,'x')),true);
  await place(cx,cy+1,8);await key('Enter');await choice();await frames(10);await key('ArrowDown');await key('Enter');await title();assert.equal(await storage(),stored0);assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);assert.equal(await storage(),stored);
  checks.push('entrada pelo debug, RAM e salvamento normal bloqueado preservados; confirmar a saída volta ao título sem transferência; armazenamento do navegador igual ao inicial');
 }finally{assert.deepEqual([errors,missing],[[],[]]);await context.close();server.close();}
}
(async()=>{
 const refs=cp.execFileSync('git',['grep','-l','--untracked','Hammerfell39_StairUp','--','data','js'],{cwd:R,encoding:'utf8'}).trim().split('\n').sort();assert.deepEqual(refs,['data/Map026.json']);
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{await Promise.all([run(browser,true),run(browser,false)]);checks.push('asset usado só pelo Map026; nenhum erro de página ou recurso ausente');
  fs.writeFileSync(path.join(OUT,'resultado.json'),JSON.stringify({base:BASE,browser:browser.version(),checks,limits:'Automação não equivale à aprovação visual do responsável. Teste completo do piloto não repetido; testes manuais adiados.'},null,2)+'\n');console.log(checks.join('\n'));
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1);});
