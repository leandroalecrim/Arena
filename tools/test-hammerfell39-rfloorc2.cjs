// Focused check of the RFLOORC#2 sample: data diff, own tileset record, two rebuilds, before/after captures, passage.
// Own ephemeral server and disposable browser contexts; never touches port 8774.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),cp=require('node:child_process'),assert=require('node:assert/strict');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const R=path.resolve(__dirname,'..'),OUT=process.env.ARENA_EVIDENCE_DIR||path.join(R,'doc/evidencias/hammerfell39-rfloorc2'),BASE=process.env.ARENA_TEST_BASE||'5664fde03cf5bf9334fd175becf820e4d3b22363';
const ASSET='Arena_Hammerfell39_RFloorC2_V01',DATA=['data/Map026.json','data/ArenaHammerfellDungeon39.json','data/MapInfos.json','data/Tilesets.json'],checks=[];
const raw=f=>fs.readFileSync(path.join(R,f)),text=f=>raw(f).toString().replace(/\r/g,''),old=f=>cp.execFileSync('git',['show',BASE+':'+f],{cwd:R,maxBuffer:60e6}),copy=v=>JSON.parse(JSON.stringify(v));
fs.mkdirSync(OUT,{recursive:true});

const frozen=DATA.map(text);for(let i=0;i<2;i++){cp.execFileSync(process.execPath,['tools/build-hammerfell-dungeon39.cjs'],{cwd:R});DATA.forEach((f,k)=>assert.equal(text(f),frozen[k],f));}
checks.push('duas reconstruções idênticas');
const map=JSON.parse(raw(DATA[0])),config=JSON.parse(raw(DATA[1])),cells=config.pending.floorHatch.cells,at=([ox,oy])=>[3+3*(63-ox),3+3*oy];assert.equal(cells.length,31);
{const m=JSON.parse(old(DATA[0])),c=JSON.parse(old(DATA[1])),n=m.width*m.height,hatch=new Set();
 for(const o of cells){const[cx,cy]=at(o);for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const i=(cy+dy)*m.width+cx+dx;hatch.add(i);
  assert.equal(map.data[i],m.data[i]-8);assert.ok(m.data[i]>=264&&m.data[i]<=267);assert.equal(map.data[n+i],768+8*(dy+1)+dx+1);assert.equal(m.data[n+i],0);}}
 for(let i=0;i<n*6;i++)if(!hatch.has(i%n)||i>=2*n)assert.equal(map.data[i],m.data[i]);
 assert.equal(map.tilesetId,18);assert.deepEqual({...map,data:0,tilesetId:0},{...m,data:0,tilesetId:0});
 c.tilesetId=18;Object.assign(c.pending.floorHatch,{asset:ASSET,status:config.pending.floorHatch.status});assert.deepEqual(config,c);assert.equal(text(DATA[2]),old(DATA[2]).toString().replace(/\r/g,''));
 const t=JSON.parse(raw(DATA[3])),t0=JSON.parse(old(DATA[3]));assert.deepEqual(t.slice(0,t0.length),t0);assert.equal(t.length,t0.length+1);
 const own=t.at(-1);assert.deepEqual({...own,id:0,name:0,note:0,tilesetNames:own.tilesetNames.slice(0,8)},{...t0[7],id:0,name:0,note:0,tilesetNames:t0[7].tilesetNames.slice(0,8)});assert.deepEqual([own.id,own.tilesetNames[8],t0[7].tilesetNames[8]],[18,ASSET,'']);
 assert.deepEqual(config.placeholders.map(p=>p.label),['RAÍZES','RAÍZES','RAÍZES','RAÍZES','COLUNA']);}
checks.push('diff restrito às 279 tiles das 31 células: cascalho na camada 0 e painel na camada 1; regiões, eventos e demais camadas iguais; tileset 18 = cópia do 7 com o slot E; registros anteriores de Tilesets.json intactos');

const types={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'};
const serve=before=>new Promise(ok=>{const s=http.createServer((q,r)=>{const n=decodeURIComponent(new URL(q.url,'http://x').pathname).replace(/^\//,'')||'index.html',f=path.join(R,n);
 if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}
 r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(before&&DATA.includes(n)?old(n):fs.readFileSync(f));}).listen(0,'127.0.0.1',()=>ok(s));});
const PICK=[[26,25],[58,11],[7,26]],VIEWS=[['sobre',0,0,2],['ao-lado',2,0,4]];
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
  for(const[k,o]of PICK.entries())for(const[n,dx,dy,d]of VIEWS){const[cx,cy]=at(o);await place(cx+dx+(o[0]===58&&dx===0?1:0),cy+dy+(o[0]===58&&dx===0?1:0),d);await p.locator('#GameCanvas').first().screenshot({path:path.join(OUT,(before?'antes':'depois')+'-'+(k+1)+'-'+n+'.png')});}
  if(before)return;
  // The panel is only floor: walk straight over a whole cell in both axes.
  const arrow={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'},step=async d=>{await key(arrow[d]);await p.waitForFunction(()=>!$gamePlayer.isMoving());await frames(2);};
  for(const o of [[26,25],[7,26]]){const[cx,cy]=at(o);
   await place(cx-2,cy,6);for(let i=1;i<=4;i++){await step(6);assert.deepEqual(await pos(),[cx-2+i,cy]);}
   await place(cx,cy-1,2);for(let i=1;i<=2;i++){await step(2);assert.deepEqual(await pos(),[cx,cy-1+i]);}}
  assert.equal(await p.evaluate(([x,y])=>$gameMap.tileset().id===18&&ImageManager.loadTileset('Arena_Hammerfell39_RFloorC2_V01').isReady()&&$gameMap.layeredTiles(x,y)[2]===777,at([26,25])),true);
  checks.push('células do painel atravessadas com o teclado nos dois eixos; nenhuma interação, queda ou transferência');
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()&&ArenaHammerfellDungeon39.load()),true);await ready();assert.equal(await p.evaluate(()=>$gameMap.tileset().tilesetNames[8]),ASSET);
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()&&!$gameSystem.isSaveEnabled()&&!DataManager.saveGame(1)&&!StorageManager.save(1,'x')),true);
  await p.evaluate(()=>ArenaHammerfellDungeon39.leave());await title();assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);assert.equal(await storage(),stored);
  checks.push('entrada pelo debug, RAM, salvamento normal bloqueado e saída preservados; armazenamento igual');
 }finally{assert.deepEqual([errors,missing],[[],[]]);await context.close();server.close();}
}
(async()=>{
 const refs=cp.execFileSync('git',['grep','-l','--untracked',ASSET,'--','data','js'],{cwd:R,encoding:'utf8'}).trim().split('\n').sort();assert.deepEqual(refs,['data/ArenaHammerfellDungeon39.json','data/Tilesets.json']);
 const users=JSON.parse(raw(DATA[3])).filter(t=>t&&t.tilesetNames.includes(ASSET)).map(t=>t.id),maps=fs.readdirSync(path.join(R,'data')).filter(f=>/^Map\d+\.json$/.test(f)&&JSON.parse(raw('data/'+f)).tilesetId===18);assert.deepEqual([users,maps],[[18],['Map026.json']]);
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{await Promise.all([run(browser,true),run(browser,false)]);checks.push('imagem usada só pelo tileset 18, e o tileset 18 só pelo Map026; nenhum erro de página ou recurso ausente');
  fs.writeFileSync(path.join(OUT,'resultado.json'),JSON.stringify({base:BASE,browser:browser.version(),checks,limits:'Automação não equivale à aprovação visual do responsável. Teste completo do piloto não repetido.'},null,2)+'\n');console.log(checks.join('\n'));
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exit(1);});
