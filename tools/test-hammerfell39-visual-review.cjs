// Joint visual-proposal review, not visual approval. Own server / disposable Chrome profile.
// Companion to test-hammerfell-dungeon39.cjs, which covers doors, contacts and RAM isolation.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),cp=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const R=path.resolve(__dirname,'..'),BASE='5664fde03cf5bf9334fd175becf820e4d3b22363',OUT=process.env.ARENA_EVIDENCE_DIR||path.join(R,'doc/evidencias/hammerfell39-visuais-combinados'),checks=[];
const raw=f=>fs.readFileSync(path.join(R,f)),read=f=>JSON.parse(raw(f)),git=(...a)=>cp.execFileSync('git',a,{cwd:R,maxBuffer:60e6}),old=f=>JSON.parse(git('show',BASE+':'+f)),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
fs.mkdirSync(OUT,{recursive:true});
const FILES=['data/Map026.json','data/ArenaHammerfellDungeon39.json','data/MapInfos.json','data/Tilesets.json'];
const frozen=FILES.map(raw);for(let i=0;i<2;i++){cp.execFileSync(process.execPath,['tools/build-hammerfell-dungeon39.cjs'],{cwd:R});FILES.forEach((f,k)=>assert.equal(hash(raw(f)),hash(frozen[k]),f+' byte-stable rebuild '+(i+1)));}
checks.push('duas reconstruções byte a byte estáveis de Map026, configuração, MapInfos e Tilesets');
const m=read(FILES[0]),c=read(FILES[1]),b=old(FILES[0]),bc=old(FILES[1]),n=m.width*m.height;
const assets={
 'NCOLUMN1.IMG':'!$Arena_Hammerfell39_Column_V01',
 'ROOTS1.IMG':'!$Arena_Hammerfell39_Roots1_V01',
 'ROOTS2.IMG':'!$Arena_Hammerfell39_Roots2_V01'
};
// Construct the complete allowed delta, independently of the generator.
const floor=old('doc/mapas/HAMMERFELL_DUNGEON39_SOURCE.json').FLOR.map(r=>r.split(' ').map(v=>parseInt(v,16)>>8));let overlays=0;
for(let y=2;y<m.height-2;y++)for(let x=2;x<m.width-2;x++){
 const ox=63-Math.floor((x-2)/3),oy=Math.floor((y-2)/3);
 if(b.data[5*n+y*m.width+x]!==1&&floor[oy][ox]===8){assert.ok(b.data[y*m.width+x]>=264&&b.data[y*m.width+x]<=267);b.data[y*m.width+x]-=8;b.data[n+y*m.width+x]=768+8*((y-2)%3)+(x-2)%3;overlays++;}
}
assert.equal(overlays,279);assert.equal(c.pending.floorHatch.cells.length,31);
for(const p of bc.props){if(!assets[p.resource])continue;const e=b.events[p.eventId];e.name=p.resource==='NCOLUMN1.IMG'?'Coluna':'Raízes no teto';e.pages[0].image.characterName=assets[p.resource];p.asset=assets[p.resource];if(p.resource.startsWith('ROOTS'))p.overhead={fadeTiles:[p.origin[0],p.origin[1]-2,p.origin[1]],opacity:150};}
const exits=b.events.filter(e=>e&&e.note==='hammerfell39.exit');assert.equal(exits.length,3);exits[0].pages[0].image.characterName='!$Arena_Hammerfell39_StairUp_V01';
b.tilesetId=18;bc.tilesetId=18;bc.placeholders=[];
bc.pending.floorHatch.asset='Arena_Hammerfell39_RFloorC2_V01';bc.pending.floorHatch.status=c.pending.floorHatch.status;
assert.equal(bc.pending.floorHatch.status,'amostra visual; nenhuma função original declarada ou implementada');
assert.deepEqual(m,b);assert.deepEqual(c,bc);
assert.deepEqual(exits.map(e=>[e.pages[0].priorityType,e.pages[0].through,e.pages[0].trigger,e.pages[0].list[0].parameters[0]]),Array(3).fill([1,true,0,'ArenaHammerfellDungeon39.exit();']));
checks.push('delta integral permitido: cinco objetos (coluna e quatro raízes), imagem STAIRUP e 279 overlays; todos os demais eventos, IDs, regiões, camadas 2–5, portas, água, encontros, geometria e recompensas iguais à base');
const sets=read(FILES[3]),sets0=old(FILES[3]);assert.equal(sets0.length,18);assert.equal(sets.length,19);assert.deepEqual(sets.slice(0,18),sets0);
const expected=JSON.parse(JSON.stringify(sets0[7]));Object.assign(expected,{id:18,name:'Hammerfell — dungeon 39 (piloto RAM)',note:sets[18].note});expected.tilesetNames[8]='Arena_Hammerfell39_RFloorC2_V01';for(let y=0;y<3;y++)for(let x=0;x<3;x++)expected.flags[768+8*y+x]=0;assert.deepEqual(sets[18],expected);
const changed=git('diff','--name-only',BASE,'--','data','js','img','audio','fonts','index.html').toString().trim().split(/\r?\n/).filter(Boolean).sort();
assert.deepEqual(changed,[FILES[0],FILES[1],FILES[3],'js/plugins/Arena_HammerfellDungeon39.js',...Object.values(assets).map(v=>'img/characters/'+v+'.png'),'img/characters/!$Arena_Hammerfell39_StairUp_V01.png','img/tilesets/Arena_Hammerfell39_RFloorC2_V01.png'].sort());
assert.equal(hash(raw('js/plugins/Arena_HammerfellDungeon39.js').toString().replace(/\r/g,'')),hash(git('show','671baaaf4cb4e24221a8fac5b488fd4fd5281d75:js/plugins/Arena_HammerfellDungeon39.js').toString().replace(/\r/g,'')));
checks.push('tileset 18 antes livre, cópia do 7 com E próprio e nove flags 0; registros 0–17 preservados; um único hook ROOTS1, nenhum outro runtime ou asset de campanha alterado');
const provenance=[['3c5ea8c','column','Column'],['671baaa','roots1','Roots1'],['66c2587','roots2','Roots2'],['b388ec8','rfloorc2','RFloorC2'],['d133ad1','stairup','StairUp']].map(([sha,slug,label])=>{
 const master='art/masters/hammerfell39-'+slug+'-v01/'+slug+'-source.png',asset=slug==='rfloorc2'?'img/tilesets/Arena_Hammerfell39_RFloorC2_V01.png':'img/characters/!$Arena_Hammerfell39_'+label+'_V01.png';
 for(const f of[master,asset])assert.equal(hash(raw(f)),hash(git('show',sha+':'+f)),f+' unchanged artwork');return{source:git('rev-parse',sha).toString().trim(),master,asset,sha256:hash(raw(asset))};
});
checks.push('cinco mestres e exportações idênticos às propostas; nenhuma arte gerada ou redesenhada');
const types={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.png':'image/png','.ttf':'font/ttf','.ogg':'audio/ogg','.m4a':'audio/mp4'};
const server=http.createServer((q,r)=>{const name=decodeURIComponent(new URL(q.url,'http://x').pathname).replace(/^\//,'')||'index.html',f=path.resolve(R,name);if(!f.startsWith(R+path.sep)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream','Cache-Control':'no-store'});fs.createReadStream(f).pipe(r);});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await chromium.launch({channel:'chrome',headless:true}),context=await browser.newContext({viewport:{width:816,height:624}}),p=await context.newPage(),errors=[],missing=[];p.setDefaultTimeout(30000);
 p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400&&!r.url().includes('__arena_dev')&&!r.url().endsWith('favicon.ico'))missing.push(r.url());});
 const frames=k=>p.evaluate(k=>new Promise((ok,no)=>{let left=k,last=Graphics.frameCount;(function f(){if(SceneManager._stopped)return no(Error('runtime stopped'));if(Graphics.frameCount!==last){last=Graphics.frameCount;left--;}left>0?requestAnimationFrame(f):ok();})();}),k);
 const key=async k=>{await p.keyboard.down(k);await frames(4);await p.keyboard.up(k);await frames(3);};
 const ready=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&$gameMap.mapId()===26&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove()&&ImageManager.isReady()&&SceneManager._scene._fadeDuration===0);
 const title=()=>p.waitForFunction(()=>window.SceneManager&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow&&SceneManager._scene._commandWindow.isOpenAndActive());
 const place=async(x,y,d=2)=>{await p.evaluate(([x,y,d])=>{$gamePlayer.locate(x,y);$gamePlayer.center(x,y);$gamePlayer.setDirection(d);},[x,y,d]);await frames(8);};
 const shot=async name=>p.locator('#GameCanvas').screenshot({path:path.join(OUT,name+'.png')});
 const walk=async d=>{await key({2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'}[d]);await p.waitForFunction(()=>!$gamePlayer.isMoving());};
 const pos=()=>p.evaluate(()=>[$gamePlayer.x,$gamePlayer.y]);
 try{
  await p.goto('http://127.0.0.1:'+server.address().port+'/');await title();
  const storage=await p.evaluate(()=>JSON.stringify(Object.entries(localStorage).sort()));
  await p.evaluate(()=>SceneManager._scene._commandWindow.selectSymbol('arenaDebugHub'));await key('Enter');
  await p.waitForFunction(()=>SceneManager._scene._entries&&SceneManager._scene._active);await frames(20);
  await p.evaluate(()=>{const s=SceneManager._scene;s._categories.select(2);s.changeCategory();s.focusEntries();s._entries.select(s._entries._list.findIndex(e=>e.symbol==='arenaHammerfellDungeon39'));});
  await p.waitForFunction(()=>SceneManager._scene._entries.isOpenAndActive()&&!SceneManager._scene._awaitNeutral);await shot('01-hub');await key('Enter');await ready();await shot('02-stairup');
  // Controlled fixture only: stationary enemies avoid interrupting the visual/collision checks.
  await p.evaluate(()=>{$gameTemp._arenaEncounterLock={id:'review-only'};$gameMap.events().filter(e=>/^ArenaEncounter/.test(e.event().note)).forEach(e=>e.setPosition(0,0));});
  const look=id=>p.evaluate(id=>{const s=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gameMap.event(id)),q=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gamePlayer);return{opacity:s.opacity,above:s.z>q.z,children:s.children.length,frame:[s._frame.width,s._frame.height],foot:[s.x-$gameMap.event(id).screenX(),s.y-$gameMap.event(id).screenY()]};},id);
  assert.equal(c.placeholders.length,0);
  for(const[k,r]of c.props.filter(v=>/^ROOTS/.test(v.resource)).entries()){
   const[x,y]=r.origin;await place(x+1,y,4);assert.deepEqual(await look(r.eventId),{opacity:255,above:true,children:0,frame:[48,112],foot:[0,0]});await shot('03-raiz-'+(k+1)+'-opaca');
   for(let yy=y-2;yy<=y;yy++){await place(x,yy);assert.equal((await look(r.eventId)).opacity,150);}
   await shot('03-raiz-'+(k+1)+'-translucida');await place(x,y+1);assert.equal((await look(r.eventId)).opacity,255);
   await place(x-1,y,6);await walk(6);assert.deepEqual(await pos(),[x,y]);await walk(6);assert.deepEqual(await pos(),[x+1,y]);
   await place(x,y-1,2);await walk(2);assert.deepEqual(await pos(),[x,y]);await walk(2);assert.deepEqual(await pos(),[x,y+1]);
  }
  checks.push('quatro raízes: sem etiquetas, quadro 48×112 e âncora preservados; passagem real por teclado nos dois eixos; opacidade 150 na faixa e 255 fora dela');
  const column=c.props.find(v=>v.resource==='NCOLUMN1.IMG'),[cx,cy]=column.origin;
  for(const[dx,dy,dir]of[[0,-1,2],[0,1,8],[-1,0,6],[1,0,4]]){await place(cx+dx,cy+dy,dir);await walk(dir);assert.deepEqual(await pos(),[cx+dx,cy+dy]);}
  await place(cx,cy-1);await shot('04-coluna-norte');await place(cx,cy+1,8);await shot('04-coluna-sul');assert.deepEqual((await look(column.eventId)).frame,[64,112]);
  checks.push('coluna na posição original: base física de um tile bloqueia os quatro lados, âncora e quadro preservados; oclusão ao norte capturada e pendente de avaliação');
  for(const[k,[ox,oy]]of[[26,25],[58,11],[7,26]].entries()){await place(3+3*(63-ox),4+3*oy,8);await shot('05-piso-'+(k+1));}
  const root=c.props.find(v=>v.resource==='ROOTS1.IMG');
  // Prove guard outside RAM without saving or loading any personal data.
  await place(...root.origin);assert.equal((await look(root.eventId)).opacity,150);
  const guard=await p.evaluate(id=>{const s=SceneManager._scene._spriteset._characterSprites.find(v=>v._character===$gameMap.event(id)),fn=ArenaContinuation.labActive;try{ArenaContinuation.labActive=()=>false;s.updateOther();return s.opacity;}finally{ArenaContinuation.labActive=fn;s.updateOther();}},root.eventId);assert.equal(guard,255);
  checks.push('hook compartilhado não aplica opacidade fora de sessão RAM (controle isolado do guard); ROOTS2 não duplica hooks');
  const exit=m.events.find(e=>e&&e.note==='hammerfell39.exit'&&e.pages[0].image.characterName),choice=()=>p.waitForFunction(()=>$gameMessage.isChoice()&&SceneManager._scene._messageWindow._choiceWindow.active);
  for(const dx of[-1,0,1]){
   await place(exit.x+dx,exit.y+1,8);await walk(8);assert.deepEqual(await pos(),[exit.x+dx,exit.y+1]);
   await key('Enter');await choice();await frames(10);if(dx===0)await shot('06-saida-dialogo');await key('Escape');await ready();assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.active()),true);
  }
  assert.deepEqual((await look(exit.id)).frame,[144,144]);assert.deepEqual((await look(exit.id)).foot,[0,0]);
  checks.push('STAIRUP: quadro 144×144 ancorado; três tiles de interação, bloqueio da célula superior, diálogo e cancelamento por teclado preservados');
  assert.equal(await p.evaluate(()=>ArenaHammerfellDungeon39.store()&&ArenaHammerfellDungeon39.load()),true);await ready();
  assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()&&!$gameSystem.isSaveEnabled()&&!DataManager.saveGame(1)&&!StorageManager.save(1,'x')),true);
  await place(exit.x,exit.y+1,8);await key('Enter');await choice();await frames(10);await key('ArrowDown');await key('Enter');await title();assert.equal(await p.evaluate(()=>ArenaContinuation.labActive()),false);
  assert.equal(await p.evaluate(()=>JSON.stringify(Object.entries(localStorage).sort())),storage);
  checks.push('guardar/carregar RAM, bloqueio de save normal e descarte ao título preservados; localStorage descartável intacto');
  assert.deepEqual([errors,missing],[[],[]]);
  fs.writeFileSync(path.join(OUT,'resultado.json'),JSON.stringify({base:BASE,browser:browser.version(),viewport:[816,624],checks,provenance,errors,missing,limits:'Verificação focal controlada; posicionamento técnico e encontros afastados somente no perfil descartável. Não é aprovação visual, save histórico ou teste manual. Teste complementar do piloto registrado separadamente.'},null,2)+'\n');console.log(checks.join('\n'));
 }catch(e){await p.screenshot({path:path.join(OUT,'falha.png')}).catch(()=>{});throw e;}finally{await context.close();await browser.close();await new Promise(r=>server.close(r));}
})().catch(e=>{console.error(e);process.exitCode=1;server.close();});
