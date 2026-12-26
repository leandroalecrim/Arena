// Seleção e retorno no mapa mundial (NAV01). Contexto descartável, campanha sintética, sem saves.
// Uso: node tools/test-world-map-selection.cjs [--base <commit>]
// --base serve só Arena_WorldMap.js do commit informado, para reproduzir o comportamento anterior.
// ARENA_EVIDENCE_DIR (opcional) recebe resultado.json e capturas. Todos os casos rodam mesmo com falhas.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),cp=require('node:child_process');
const {chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const root=path.resolve(__dirname,'..'),at=process.argv.indexOf('--base'),base=at<0?null:process.argv[at+1];
const out=process.env.ARENA_EVIDENCE_DIR,plugin='js/plugins/Arena_WorldMap.js';
const old=base&&cp.execFileSync('git',['show',base+':'+plugin],{cwd:root});
const types={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.png':'image/png'};
const server=http.createServer((q,r)=>{
 const rel=decodeURIComponent(new URL(q.url,'http://x').pathname).slice(1)||'index.html',file=path.resolve(root,rel);
 if(!file.startsWith(root+path.sep)){r.writeHead(403);return r.end();}
 if(old&&rel===plugin){r.writeHead(200,{'Content-Type':types['.js']});return r.end(old);}
 fs.readFile(file,(e,b)=>{r.writeHead(e?404:200,{'Content-Type':types[path.extname(file)]||'application/octet-stream'});r.end(b);});
});
const results=[];
function check(mode,name,actual,expected){const ok=JSON.stringify(actual)===JSON.stringify(expected);results.push({mode,name,ok,actual,expected});}

async function session(browser,url,mode){
 const touch=mode==='toque',context=await browser.newContext({viewport:{width:1100,height:850},hasTouch:touch}),p=await context.newPage(),errors=[];
 p.setDefaultTimeout(20000);p.on('pageerror',e=>errors.push(e.message));
 const cdp=await context.newCDPSession(p);
 const title=()=>p.waitForFunction(()=>window.ArenaWorldMap&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
 const map=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gamePlayer.canMove()&&!$gamePlayer.isTransferring());
 const world=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_ArenaWorldMap&&SceneManager._scene._list&&SceneManager._scene._list._ready&&SceneManager._scene._list.active);
 const confirm=()=>p.waitForFunction(()=>SceneManager._scene._confirm.active&&SceneManager._scene._confirm._ready);
 const frames=()=>p.evaluate(()=>new Promise(done=>{const n=Graphics.frameCount;(function wait(){Graphics.frameCount>=n+4?done():requestAnimationFrame(wait);})();}));
 const key=async k=>{await p.keyboard.press(k,{delay:90});await frames();};
 const press=async(pt,fingers=1)=>{
  const box=await p.locator('#GameCanvas').boundingBox(),size=await p.evaluate(()=>[Graphics.width,Graphics.height]);
  const x=box.x+pt.x*box.width/size[0],y=box.y+pt.y*box.height/size[1];
  if(touch){const points=Array.from({length:fingers},(_,i)=>({x:x+i*40,y,id:i}));await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:points});await p.waitForTimeout(90);await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});}
  else await p.mouse.click(x,y,{delay:90,button:fingers===2?'right':'left'});
  await frames();
 };
 const point=async id=>press(await p.evaluate(id=>{const w=SceneManager._scene._map,h=w._hits.find(h=>h.id===id);return {x:w.x+w.padding+h.x,y:w.y+w.padding+h.y};},id));
 // Traz a linha à vista sem selecioná-la; a seleção vem do clique ou toque.
 const row=async id=>press(await p.evaluate(id=>{const w=SceneManager._scene._list,n=w.rows.findIndex(r=>r.id===id);if(n<w.topRow()||n>w.bottomRow())w.setTopRow(n);const r=w.itemRect(n);return {x:w.x+w.padding+r.x+r.width/2,y:w.y+w.padding+r.y+r.height/2};},id));
 const back=()=>touch?press({x:120,y:50},2):key('Escape');
 const focus=()=>p.evaluate(()=>{const s=SceneManager._scene,l=s._list,n=l.index(),r=l._cursorRect;return {level:s._province||'tamriel',list:l.currentExt(),map:s._map._selection,visible:n>=l.topRow()&&n<=l.bottomRow()&&r.width>0&&r.y>=0&&r.y+r.height<=l.contentsHeight(),active:l.active};});
 const at=(level,id)=>({level,list:id,map:id,visible:true,active:true});
 const asked=()=>p.evaluate(()=>{const s=SceneManager._scene;return {target:s._target,list:s._list.currentExt(),map:s._map._selection,option:s._confirm.currentSymbol()};});
 const ask=id=>({target:id,list:id,map:id,option:'cancel'});
 const sequence=()=>p.evaluate(()=>ArenaWorldMap.state().sequence);
 const shot=async n=>{if(out)await p.locator('#GameCanvas').screenshot({path:path.join(out,mode+'-'+n+'.png')});};
 const test=(name,a,e)=>check(mode,name,a,e);
 const openProvince=async id=>{if(mode==='teclado'){const n=await p.evaluate(id=>{const l=SceneManager._scene._list;return l.rows.findIndex(r=>r.id===id)-l.index();},id);for(let i=0;i<Math.abs(n);i++)await key(n>0?'ArrowDown':'ArrowUp');await key('Enter');}else await point(id);await world();};
 const choose=async id=>{ // seleção sem abrir confirmação
  if(mode==='teclado'){const n=await p.evaluate(id=>{const l=SceneManager._scene._list;return l.rows.findIndex(r=>r.id===id)-l.index();},id);for(let i=0;i<Math.abs(n);i++)await key(n>0?'ArrowDown':'ArrowUp');}
  else if(await p.evaluate(id=>SceneManager._scene._list.currentExt()!==id,id))await row(id);
 };

 await p.goto(url);await title();await p.evaluate(()=>ArenaRihad.preview());await map();
 const raw=await p.evaluate(()=>JsonEx.stringify({system:$gameSystem,screen:$gameScreen,timer:$gameTimer,switches:$gameSwitches,variables:$gameVariables,selfSwitches:$gameSelfSwitches,actors:$gameActors,party:$gameParty,map:$gameMap,player:$gamePlayer}));
 await p.evaluate(()=>ArenaContinuation.leaveLab());await title();
 await p.evaluate(raw=>{DataManager.extractSaveContents(JsonEx.parse(raw));SceneManager.goto(Scene_Map);},raw);await map();
 // Stonekeep revelado, Fang Lair ainda secreto; Rihad é o local atual.
 await p.evaluate(()=>{const q=ArenaQuests.snapshot('MQ02');ArenaPersistence.setQuest('MQ02',40,Object.assign({},q.objectives,{parchmentRequest:true}),false);});
 const snapshot=()=>p.evaluate(()=>JSON.stringify([$gameSystem._persistentState,$gameParty,$gameActors,$gameMap.mapId(),$gamePlayer.x,$gamePlayer.y]));
 const before=await snapshot();

 await key('m');await world();
 await openProvince('skyrim');
 const first=await p.evaluate(()=>SceneManager._scene._list.rows[0].id);
 test('3b primeira abertura sem local atual: seleção válida',await focus(),at('skyrim',first));
 const deep=await p.evaluate(()=>SceneManager._scene._list.rows[20].id);
 await choose(deep);await back();await world();
 test('1 volta a Tamriel na província aberta',await focus(),at('tamriel','skyrim'));
 await openProvince('hammerfell');
 test('3a primeira abertura: local atual',await focus(),at('hammerfell','rihad'));await shot('primeira-abertura');
 test('sigilo: Fang Lair ausente',await p.evaluate(()=>[SceneManager._scene._list.rows.some(r=>r.id==='fang'),SceneManager._scene._map._hits.some(h=>h.id==='fang')]),[false,false]);

 // Destino atual e indisponível: motivo, sem confirmação.
 const blocked=await p.evaluate(()=>SceneManager._scene._list.rows.find(r=>!r.enabled&&r.id!=='rihad').id);
 for(const id of ['rihad',blocked]){
  await choose(id);if(mode==='teclado')await key('Enter');else await point(id);await world();
  test('bloqueado não confirma: '+(id==='rihad'?'atual':'indisponível'),[await focus(),await p.evaluate(()=>SceneManager._scene._confirm.active)],[at('hammerfell',id),false]);
 }
 // Disponível: com outra linha em destaque, escolher Stonekeep.
 if(mode==='teclado'){await choose('stonekeep');await key('Enter');}else await point('stonekeep');
 await confirm();test(mode==='teclado'?'4 confirmação pela lista (teclado)':'4 confirmação por ponto do mapa',await asked(),ask('stonekeep'));await shot('confirmacao');
 // Cancelar pela opção e pelo comando de cancelar.
 if(mode==='teclado')await key('Enter');else await press(await p.evaluate(()=>{const w=SceneManager._scene._confirm,r=w.itemRect(1);return {x:w.x+w.padding+r.x+r.width/2,y:w.y+w.padding+r.y+r.height/2};}));
 await world();test('5 opção Cancelar preserva seleção e foco',await focus(),at('hammerfell','stonekeep'));
 if(mode==='teclado')await key('Enter');else await row('stonekeep');
 await confirm();test('4 confirmação pela linha selecionada',await asked(),ask('stonekeep'));
 await back();await world();test('5 comando de cancelar preserva seleção e foco',await focus(),at('hammerfell','stonekeep'));

 await back();await world();test('1 volta a Tamriel em Hammerfell',await focus(),at('tamriel','hammerfell'));await shot('retorno-tamriel');
 await openProvince('hammerfell');test('2 reabre Hammerfell em Stonekeep',await focus(),at('hammerfell','stonekeep'));
 await back();await world();await openProvince('skyrim');test('2 reabre Skyrim no destino distante',await focus(),at('skyrim',deep));await shot('reabertura');
 await back();await world();
 // Destino lembrado que deixou de existir: usa o local atual. Remoção só na resposta desta página.
 await p.evaluate(()=>{const f=ArenaWorldMap.entries;window.__entries=f;ArenaWorldMap.entries=v=>f(v).filter(r=>r.id!=='stonekeep');});
 await openProvince('hammerfell');test('2 destino inexistente recai no local atual',await focus(),at('hammerfell','rihad'));
 await p.evaluate(()=>{ArenaWorldMap.entries=window.__entries;});
 await back();await world();
 test('nenhuma viagem iniciada',await sequence(),0);
 await back();await map();
 test('campanha, posição e estado persistente intactos',await snapshot()===before,true);
 // Nova abertura do mapa: nada lembrado.
 await key('m');await world();await openProvince('skyrim');test('nova sessão do mapa não herda seleção',await focus(),at('skyrim',first));
 await back();await world();
 // Viagem disponível continua funcionando para o destino em destaque.
 await openProvince('hammerfell');await choose('stonekeep');if(mode==='teclado')await key('Enter');else await point('stonekeep');await confirm();
 await key('ArrowUp');await key('Enter');await map();
 test('viagem confirmada chega ao destino',await p.evaluate(()=>{const t=ArenaWorldMap.state().trip;return [t.locationId,t.phase,ArenaWorldMap.location()];}),['stonekeep','arrived','stonekeep']);
 // Dentro da dungeon: só consulta, local atual é Stonekeep.
 await key('m');await world();await openProvince('hammerfell');test('3a dentro de Stonekeep: local atual',await focus(),at('hammerfell','stonekeep'));
 await choose('rihad');if(mode==='teclado')await key('Enter');else await point('rihad');await world();
 test('dungeon continua só consulta',[await sequence(),await p.evaluate(()=>SceneManager._scene._confirm.active)],[1,false]);
 test('sem erros de página',errors,[]);
 await context.close();
}
(async()=>{
 if(out)fs.mkdirSync(out,{recursive:true});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port+'/';
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
  await Promise.all(['teclado','mouse','toque'].map(m=>session(browser,url,m).catch(e=>results.push({mode:m,name:'roteiro interrompido',ok:false,actual:String(e.stack).slice(0,700),expected:null}))));
  results.sort((a,b)=>a.mode.localeCompare(b.mode));
  for(const r of results)console.log((r.ok?'ok    ':'FALHA ')+r.mode+' | '+r.name+(r.ok?'':'\n        obtido   '+JSON.stringify(r.actual)+'\n        esperado '+JSON.stringify(r.expected)));
  const failed=results.filter(r=>!r.ok).length;console.log((base?'base '+base:'árvore atual')+': '+(results.length-failed)+' ok, '+failed+' falhas');
  if(out)fs.writeFileSync(path.join(out,'resultado.json'),JSON.stringify({plugin:base||'árvore atual',browser:browser.version(),results},null,1)+'\n');
  process.exitCode=failed?1:0;
 }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
