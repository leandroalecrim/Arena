// Focused check of the ROOTS1 sample: data diff, two rebuilds, before/after captures, passage and overhead fade.
// Own ephemeral server and disposable browser contexts; never touches port 8774.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),cp=require('node:child_process'),assert=require('node:assert/strict');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const R=path.resolve(__dirname,'..'),OUT=process.env.ARENA_EVIDENCE_DIR||path.join(R,'doc/evidencias/hammerfell39-roots1'),BASE=process.env.ARENA_TEST_BASE||'1e962062b0b6ee044592a932c15e7744d693493f';
const ASSET='!$Arena_Hammerfell39_Roots1_V01',DATA=['data/Map026.json','data/ArenaHammerfellDungeon39.json','data/MapInfos.json'],checks=[];
const raw=f=>fs.readFileSync(path.join(R,f)),text=f=>raw(f).toString().replace(/\r/g,''),old=f=>cp.execFileSync('git',['show',BASE+':'+f],{cwd:R,maxBuffer:60e6}),copy=v=>JSON.parse(JSON.stringify(v));
fs.mkdirSync(OUT,{recursive:true});

const frozen=DATA.map(text);for(let i=0;i<2;i++){cp.execFileSync(process.execPath,['tools/build-hammerfell-dungeon39.cjs'],{cwd:R});DATA.forEach((f,k)=>assert.equal(text(f),frozen[k],f));}
checks.push('duas reconstruções idênticas');
const map=JSON.parse(raw(DATA[0])),config=JSON.parse(raw(DATA[1])),roots=config.props.filter(p=>p.resource==='ROOTS1.IMG');assert.equal(roots.length,2);
{const m=JSON.parse(old(DATA[0])),c=JSON.parse(old(DATA[1])),ids=roots.map(p=>p.eventId);
 for(const p of roots){const e=m.events[p.eventId];assert.equal(e.pages[0].image.characterName,'');assert.ok(e.pages[0].through&&e.pages[0].priorityType===2);e.pages[0].image.characterName=ASSET;e.name='Raízes no teto';
  const q=c.props.find(v=>v.eventId===p.eventId);q.asset=ASSET;q.overhead={fadeTiles:[p.origin[0],p.origin[1]-2,p.origin[1]],opacity:150};}
 assert.deepEqual(map,m);c.placeholders=c.placeholders.filter(p=>!ids.includes(p.eventId));assert.deepEqual(config,c);
 assert.deepEqual(config.placeholders.map(p=>[p.label,config.props.find(v=>v.eventId===p.eventId).resource]),[['RAÍZES','ROOTS2.IMG'],['RAÍZES','ROOTS2.IMG'],['COLUNA','NCOLUMN1.IMG']]);assert.equal(text(DATA[2]),old(DATA[2]).toString().replace(/\r/g,''));}
checks.push('diff restrito às duas ocorrências ROOTS1: imagem, nome, asset, faixa de transparência e etiquetas; ROOTS2, coluna, tiles, regiões, passagem e prioridade iguais');

const types={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'};
const serve=before=>new Promise(ok=>{const s=http.createServer((q,r)=>{const n=decodeURIComponent(new URL(q.url,'http://x').pathname).replace(/^\//,'')||'index.html',f=path.join(R,n);
 if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}
 r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(before&&DATA.includes(n)?old(n):fs.readFileSync(f));}).listen(0,'127.0.0.1',()=>ok(s));});
const VIEWS=[['ao-lado',1,0,4],['embaixo',0,0,8],['ao-norte',0,-1,2]];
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
  for(const[k,{origin:[cx,cy]}]of roots.entries())for(const[n,dx,dy,d]of VIEWS){await place(cx+dx,cy+dy,d);await p.locator('#GameCanvas').first().screenshot({path:path.join(OUT,(before?'antes':'depois')+'-'+(k+1)+'-'+n+'.png')});}
  if(before)return;
  // Passable in both axes; drawn above the player and faded only while the player is under it.
  const arrow={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'},step=async d=>{await key(arrow[d]);await p.waitForFunction(()=>!$gamePlayer.isMoving());await frames(2);};
  for(const{eventId,origin:[cx,cy],overhead}of roots){
   await place(cx-1,cy,6);await step(6);assert.deepEqual(await pos(),[cx,cy]);await step(6);assert.deepEqual(await pos(),[cx+1,cy]);
   await place(cx,cy-1,2);await step(2);assert.deepEqual(await pos(),[cx,cy]);await step(2);assert.deepEqual(await pos(),[cx,cy+1]);
   const look=async(x,y)=>{await place(x,y,2);return p.evaluate(id=>{const s=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gameMap.event(id)),q=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gamePlayer);return{opacity:s.opacity,above:s.z>q.z,children:s.children.length,frame:[s._frame.width,s._frame.height],foot:[s.x-$gameMap.event(id).screenX(),s.y-$gameMap.event(id).screenY()]};},eventId);};
   const fade=[];for(let y=overhead.fadeTiles[1];y<=overhead.fadeTiles[2];y++)if(await p.evaluate(([x,y])=>$gameMap.isPassable(x,y,2)||$gameMap.isPassable(x,y,8),[cx,y]))fade.push(await look(cx,y));
   for(const v of fade)assert.deepEqual(v,{opacity:150,above:true,children:0,frame:[48,112],foot:[0,0]});
   for(const[x,y]of[[cx+1,cy],[cx-1,cy],[cx,cy+1]])assert.deepEqual(await look(x,y),{opacity:255,above:true,children:0,frame:[48,112],foot:[0,0]});
  }
  checks.push('duas ocorrências passáveis nos dois eixos com o teclado; acima do personagem, transparentes só com ele embaixo, opacas ao lado; âncora no tile de origem; sem etiqueta');
  await p.evaluate(()=>{const ids=$arenaHammerfellDungeon39.placeholders.map(v=>v.eventId);window.__marks=ids.every(id=>SceneManager._scene._spriteset._characterSprites.find(s=>s._character===$gameMap.event(id)).children.length===1);});
  assert.equal(await p.evaluate(()=>window.__marks),true);checks.push('ROOTS2 e coluna continuam com etiqueta');
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()&&ArenaHammerfellDungeon39.load()),true);await ready();assert.equal(await p.evaluate(ids=>ids.every(id=>$gameMap.event(id).characterName()==='!$Arena_Hammerfell39_Roots1_V01'),roots.map(v=>v.eventId)),true);
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()&&!$gameSystem.isSaveEnabled()&&!DataManager.saveGame(1)&&!StorageManager.save(1,'x')),true);
  await p.evaluate(()=>ArenaHammerfellDungeon39.leave());await title();assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);assert.equal(await storage(),stored);
  checks.push('entrada pelo debug, RAM, salvamento normal bloqueado e saída preservados; armazenamento igual');
 }finally{assert.deepEqual([errors,missing],[[],[]]);await context.close();server.close();}
}
(async()=>{
 const refs=cp.execFileSync('git',['grep','-l','--untracked',ASSET.slice(2),'--','data','js'],{cwd:R,encoding:'utf8'}).trim().split('\n').sort();assert.deepEqual(refs,['data/ArenaHammerfellDungeon39.json','data/Map026.json']);
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{await Promise.all([run(browser,true),run(browser,false)]);checks.push('asset usado só pelo Map026; nenhum erro de página ou recurso ausente');
  fs.writeFileSync(path.join(OUT,'resultado.json'),JSON.stringify({base:BASE,browser:browser.version(),checks,limits:'Automação não equivale à aprovação visual do responsável. Teste completo do piloto não repetido.'},null,2)+'\n');console.log(checks.join('\n'));
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1);});
