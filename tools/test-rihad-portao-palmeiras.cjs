// Focal: portão da corte (R1) e palmeiras PALM2 (R2) de Rihad. Chrome isolado, sessão em RAM, sem saves.
// Uso: node tools/test-rihad-portao-palmeiras.cjs portao|palmeiras <pasta de saída> [--medir]
// --medir apenas registra o estado (usado no "antes"); sem ele, as expectativas são conferidas.
// --material-base b572191 verifies the exact authorized material delta before historical comparison.
// Requer Playwright e sharp em NODE_PATH.
const fs=require('fs'),path=require('path'),http=require('http'),cp=require('child_process'),assert=require('assert/strict');
const R=path.resolve(__dirname,'..'),BASE='0552c8deadfb48cc14988c148c70e9668b0dd19b';
const modo=process.argv[2],out=path.resolve(process.argv[3]||path.join(R,'tmp/rihad-'+modo)),medir=process.argv.includes('--medir');
const read=f=>JSON.parse(fs.readFileSync(path.join(R,f),'utf8')),base=f=>JSON.parse(cp.execFileSync('git',['show',BASE+':'+f],{cwd:R,maxBuffer:60e6}));
const map=read('data/Map009.json'),old=base('data/Map009.json'),W=map.width,H=map.height,N=W*H;
// Opt-in: accept only the independently verified218-cell material correction.
const materialArg=process.argv.indexOf('--material-base'),materialBase=materialArg>=0?process.argv[materialArg+1]:null;
const comparison=materialBase?require('./rihad-material-correction.cjs').historicalMap(map,materialBase):map;
const bits=(m,flags,x,y)=>{let b=0;for(const bit of[1,2,4,8]){let livre=false;for(const z of[3,2,1,0]){const f=flags[m.data[z*N+y*W+x]];if(!(f&16)){livre=!(f&bit);break;}}if(!livre)b|=bit;}return b;};

function estatico(){
 const f=read('data/Tilesets.json')[map.tilesetId].flags,g=base('data/Tilesets.json')[old.tilesetId].flags,mudou=[];
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const a=bits(old,g,x,y),d=bits(map,f,x,y);if(a!==d)mudou.push({celula:[x,y],antes:a,depois:d});}
 return{passagemAlterada:mudou,eventosIguais:JSON.stringify(map.events)===JSON.stringify(old.events),regioesIguais:JSON.stringify(map.data.slice(5*N))===JSON.stringify(old.data.slice(5*N)),
  desenhoIgual:JSON.stringify(comparison.data.slice(0,2*N))===JSON.stringify(old.data.slice(0,2*N))};
}

const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'};
const servidor=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));
 fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'Content-Type':mime[path.extname(f)]||'application/octet-stream'});r.end(b);});});
const tecla={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'};

(async()=>{
 fs.mkdirSync(out,{recursive:true});const res={modo,base:BASE,materialBase,estatico:estatico()};
 await new Promise(k=>servidor.listen(0,'127.0.0.1',k));
 const{chromium}=require('playwright'),sharp=require('sharp'),b=await chromium.launch({channel:'chrome',headless:true});
 try{
  const p=await(await b.newContext({viewport:{width:1100,height:850},hasTouch:true})).newPage(),erros=[];
  const cdp=await p.context().newCDPSession(p);p.on('pageerror',e=>erros.push(e.message));p.setDefaultTimeout(20000);
  await p.goto('http://127.0.0.1:'+servidor.address().port+'/');
  await p.waitForFunction(()=>window.ArenaRihadDecor&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  await p.evaluate(()=>ArenaRihad.preview());
  const pronto=id=>p.waitForFunction(id=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gameMap.mapId()===id&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove(),id);
  await pronto(9);assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false,'A sessão deve bloquear saves');
  const pos=()=>p.evaluate(()=>[$gameMap.mapId(),$gamePlayer.x,$gamePlayer.y,$gamePlayer.direction()]);
  const por=(x,y,d)=>p.evaluate(([x,y,d])=>{$gameMap.events().forEach(e=>e._waitCount=99999);$gameTemp.clearDestination();$gamePlayer.locate(x,y);$gamePlayer.setDirection(d);
   const s=SceneManager._scene;[s._rihadMarkers,s._courtLabels].forEach(v=>{if(v)v.renderable=false;});},[x,y,d]);
  const parado=async()=>{await p.waitForTimeout(420);await p.waitForFunction(()=>!$gamePlayer.isMoving()&&!$gamePlayer.isTransferring()&&!SceneManager.isSceneChanging()&&SceneManager._scene instanceof Scene_Map&&SceneManager._scene.isActive());};
  const passo=async(x,y,d)=>{await por(x,y,d);await p.keyboard.press(tecla[d],{delay:85});await parado();return{de:[x,y],tecla:tecla[d],para:await pos()};};
  // Recorte ampliado 2x sem interpolação; nenhum pixel do jogo é editado.
  const foto=async(n,w=480,h=336)=>{await p.waitForFunction(()=>ImageManager.isReady());await p.waitForTimeout(160);
   const c=await p.evaluate(()=>[$gamePlayer.screenX(),$gamePlayer.screenY()-24]),g=await p.locator('#GameCanvas').screenshot(),m=await sharp(g).metadata();
   const l=Math.max(0,Math.min(m.width-w,Math.round(c[0]-w/2))),t=Math.max(0,Math.min(m.height-h,Math.round(c[1]-h/2)));
   const corte=sharp(g).extract({left:l,top:t,width:w,height:h});if(!n)return corte.png().toBuffer();await corte.resize(w*2,h*2,{kernel:'nearest'}).png({palette:true}).toFile(path.join(out,n+'.png'));};
  const pontoTela=(x,y)=>p.evaluate(([x,y])=>{const r=Graphics._canvas.getBoundingClientRect();return[r.x+($gameMap.adjustX(x)*48+24)*r.width/Graphics.width,r.y+($gameMap.adjustY(y)*48+24)*r.height/Graphics.height];},[x,y]);
  // Clique ou toque; registra cada célula percorrida até transferir ou parar.
  const apontar=async(de,alvo,toque)=>{await por(...de);await p.waitForTimeout(80);
   await p.evaluate(()=>{window.__r=[];const f=()=>{if(!window.__r)return;const k=$gameMap.mapId()+':'+$gamePlayer.x+','+$gamePlayer.y;if(__r[__r.length-1]!==k)__r.push(k);requestAnimationFrame(f);};f();});
   const c=await pontoTela(...alvo);if(toque){const t=[{x:c[0],y:c[1]}];await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:t});await p.waitForTimeout(90);await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});}else await p.mouse.click(...c,{delay:85});
   await p.waitForFunction(()=>$gameMap.mapId()!==9,null,{timeout:3500}).catch(()=>{});await parado();
   const rota=await p.evaluate(()=>{const r=__r;__r=null;return r;});const fim=await pos();await p.evaluate(()=>$gameTemp.clearDestination());return{de:de.slice(0,2),alvo,toque:!!toque,rota,para:fim};};
  const voltar=async()=>{await p.evaluate(()=>$gamePlayer.reserveTransfer(9,360,381,8,0));await pronto(9);};
  const recursos=()=>p.evaluate(()=>{const g=JSON.parse(JSON.stringify($gameParty));delete g._steps;return JSON.stringify({a:$gameActors,g,s:$gameSystem._persistentState});});

  if(modo==='portao'){
   const inicio=await recursos();
   await por(357,383,6);await foto('frente');
   res.lateralEsquerda=await passo(358,384,6);await foto('lateral-esquerda');
   res.lateralDireita=await passo(362,384,4);await foto('lateral-direita');
   res.descidaEsquerda=await passo(359,383,2);res.descidaDireita=await passo(361,383,2);
   res.subidaEsquerda=await passo(359,385,8);res.subidaDireita=await passo(361,385,8);
   await por(360,385,8);res.porTras=await passo(360,385,8);if(res.porTras.para[0]===9)await foto('por-tras');else await voltar();
   // Entrada frontal com a tecla mantida: uma única transferência.
   await por(360,383,2);await p.keyboard.down('ArrowDown');await p.waitForFunction(()=>$gameMap.mapId()===11);await parado();await p.waitForTimeout(500);
   res.entradaMantida=await pos();await p.keyboard.up('ArrowDown');await pronto(11);
   // Saída pelo evento real da corte, com a tecla mantida ao chegar.
   const saida=await p.evaluate(()=>{const e=$gameMap.event($arenaRihad.court.exitEventId);return[e.x,e.y];});
   await p.evaluate(([x,y])=>{$gamePlayer.locate(x,y-1);$gamePlayer.setDirection(2);},saida);
   await p.keyboard.down('ArrowDown');await p.waitForFunction(()=>$gameMap.mapId()===9);await parado();await p.waitForTimeout(700);res.saidaMantida=await pos();await p.keyboard.up('ArrowDown');await pronto(9);await foto('retorno');
   res.reaproximacao=[];for(let i=0;i<3;i++){await p.keyboard.press('ArrowDown',{delay:85});await parado();res.reaproximacao.push(await pos());}
   await pronto(11);await voltar();
   res.clique=[];for(const[de,alvo,toque]of[[[360,381,2],[360,384]],[[357,383,6],[360,384],true],[[360,385,8],[360,384]],[[360,385,8],[360,384],true],[[358,384,6],[359,384]],[[362,384,4],[361,384],true]]){
    res.clique.push(await apontar(de,alvo,toque));if((await pos())[0]===11){await pronto(11);await voltar();}}
   // Condição narrativa não atendida: não entra, e o personagem recua livremente.
   await p.evaluate(()=>{const s=MVStateStore.read('arena');window.__q=JSON.stringify(s.quests.MQ02);s.quests.MQ02.stage=5;MVStateStore.replace('arena',s);});
   res.semCondicao=[await passo(360,383,2)];for(const d of[2,4,6,8]){await p.keyboard.press(tecla[d],{delay:85});await parado();res.semCondicao.push({tecla:tecla[d],para:await pos()});if((await pos())[2]!==384)break;}
   await p.evaluate(()=>{const s=MVStateStore.read('arena');s.quests.MQ02=JSON.parse(window.__q);MVStateStore.replace('arena',s);});
   // Partida guardada antes da correção sobre a folha: conteúdo serializado em RAM.
   res.retomada=[];for(const[x,y]of[[359,384],[361,384],[360,384],[360,385],[360,381]]){
    await por(x,y,2);await p.evaluate(()=>{ArenaContinuation.memorySave();ArenaContinuation.memoryLoad();SceneManager.goto(Scene_Map);});await pronto(9);
    res.retomada.push(await p.evaluate(o=>{const de=[$gamePlayer.x,$gamePlayer.y],q=[de],v=new Set([de.join()]);for(let i=0;i<q.length&&!v.has('360,381');i++)for(const d of[2,4,6,8])if($gamePlayer.canPass(q[i][0],q[i][1],d)){const n=[$gameMap.xWithDirection(q[i][0],d),$gameMap.yWithDirection(q[i][1],d)];if(!v.has(n.join())){v.add(n.join());q.push(n);}}
     return{guardada:o,retomada:de,alcancaRihad:v.has('360,381')};},[x,y]));}
   res.recursosPreservados=(await recursos())===inicio;
   if(!medir){const s=res.estatico,e=(a,b)=>assert.deepEqual(a.para.slice(0,3),b);
    assert.deepEqual(s.passagemAlterada,[{celula:[359,384],antes:0,depois:15},{celula:[360,384],antes:0,depois:7},{celula:[361,384],antes:0,depois:15}]);
    assert(s.eventosIguais&&s.regioesIguais&&s.desenhoIgual&&res.recursosPreservados);
    e(res.lateralEsquerda,[9,358,384]);e(res.lateralDireita,[9,362,384]);e(res.descidaEsquerda,[9,359,383]);e(res.descidaDireita,[9,361,383]);e(res.subidaEsquerda,[9,359,385]);e(res.subidaDireita,[9,361,385]);e(res.porTras,[9,360,385]);
    const c=read('data/ArenaRihad.json').court,dentro=[11,c.entry.x,c.entry.y,8];assert.deepEqual(res.entradaMantida,dentro);assert.deepEqual(res.saidaMantida,[9,360,381,8]);
    assert.deepEqual(res.reaproximacao.map(v=>v.slice(0,3)),[[9,360,382],[9,360,383],[11,c.entry.x,c.entry.y]]);
    res.clique.slice(0,4).forEach(v=>{assert.deepEqual(v.para,dentro);const r=v.rota.filter(k=>k.startsWith('9:'));assert.equal(r[r.length-1],'9:360,384');assert.equal(r[r.length-2],'9:360,383','Entrada só pela frente');});
    res.clique.slice(4).forEach(v=>{assert.equal(v.para[0],9);assert(!v.rota.some(k=>['9:359,384','9:361,384'].includes(k)));});
    assert.deepEqual(res.semCondicao.map(v=>v.para.slice(0,3)),[[9,360,384],[9,360,384],[9,360,384],[9,360,384],[9,360,383]]);
    assert(res.retomada.every(v=>v.alcancaRihad)&&res.retomada.slice(0,2).every(v=>String(v.guardada)!==String(v.retomada))&&res.retomada.slice(2).every(v=>String(v.guardada)===String(v.retomada)));
   }
  }else if(modo==='palmeiras'){
   const decor=map.arenaDecor.filter(d=>d.type!=='courtDoor'),semDesvio=v=>v.map(d=>JSON.stringify({...d,profile:0,renderOffset:0}));
   res.cadastro={bases:JSON.stringify(semDesvio(decor))===JSON.stringify(semDesvio(old.arenaDecor)),
    desvioAlterado:decor.filter((d,i)=>String(d.renderOffset)!==String(old.arenaDecor[i].renderOffset)).map(d=>[d.type,d.x,d.y,d.renderOffset])};
   // Posição real do sprite e 8 últimas fileiras opacas, em px relativos à célula lógica (0..48).
   res.palmeiras=await p.evaluate(()=>{const ss=SceneManager._scene._spriteset._characterSprites;return $dataMap.arenaDecor.filter(d=>/^PALM/.test(d.type)).map(d=>{
    const e=$gameMap.events().find(e=>e.event().note==='ArenaScenery:'+d.id),s=ss.find(s=>s._character===e);s.update();const f=s._frame,a=s.bitmap._context.getImageData(f.x,f.y,f.width,f.height).data,op=(x,y)=>a[(y*f.width+x)*4+3]>128;
    let fim=f.height-1;while(![...Array(f.width).keys()].some(x=>op(x,fim)))fim--;const faixa=(y0,y1)=>{let l=1e9,r=-1;for(let y=y0;y<=y1;y++)for(let x=0;x<f.width;x++)if(op(x,y)){l=Math.min(l,x);r=Math.max(r,x+1);}return[l,r];};
    const dx=s.x-e.screenX(),o=24-f.width/2+dx,t=faixa(fim-7,fim),c=faixa(0,fim);
    const x0=Math.floor((d.x*48+o+c[0])/48),x1=Math.floor((d.x*48+o+c[1]-1)/48),sob=(x,y)=>x>=x0&&x<=x1&&y>d.y-3&&y<=d.y;
    return{tipo:d.type,celula:[d.x,d.y],desvioReal:dx,tronco:t.map(v=>v+o),centroTronco:(t[0]+t[1])/2+o,copa:c.map(v=>v+o),escala:[s.scale.x,s.scale.y],
     sobPortasOuAcessos:$dataMap.arenaArchitectureEntries.filter(v=>sob(v.x,v.y)||sob(v.approach[0],v.approach[1])).map(v=>v.id),
     sobPlacas:$dataMap.arenaDecorSigns.filter(v=>sob(v.x,v.y)).map(v=>v.id),sobOutrosEventos:$dataMap.events.filter(v=>v&&v.id!==e.eventId()&&sob(v.x,v.y)).map(v=>v.name)};});});
   const alvo=res.palmeiras.filter(v=>v.tipo==='PALM2.IMG'),quadros=[];res.aproximacoes=[];
   for(const v of alvo){const[x,y]=v.celula,lados={};
    for(const[n,a,c,d]of[['norte',x,y-1,2],['sul',x,y+1,8],['oeste',x-1,y,6],['leste',x+1,y,4]]){await por(a,c,d);await p.keyboard.press(tecla[d],{delay:70});await p.waitForTimeout(90);await p.waitForFunction(()=>!$gamePlayer.isMoving());const q=await pos();lados[n]=q[1]===a&&q[2]===c?'barrado':'passou para '+q.slice(1,3);}
    res.aproximacoes.push({celula:v.celula,lados});quadros.push(await foto(null,240,240));
   }
   await sharp({create:{width:4*244,height:3*244,channels:3,background:'#fff'}}).composite(quadros.map((input,i)=>({input,left:i%4*244,top:Math.floor(i/4)*244}))).png({palette:true}).toFile(path.join(out,'ocorrencias.png'));
   await por(364,9,4);await foto('exemplo-363-9');await por(129,170,2);await foto('beco-atras');await por(129,172,8);await foto('beco-frente');
   if(!medir){assert(res.estatico.eventosIguais&&res.estatico.regioesIguais&&res.estatico.desenhoIgual&&res.cadastro.bases);
    assert.deepEqual(res.estatico.passagemAlterada.map(v=>v.celula),[[359,384],[360,384],[361,384]],'Somente as células de R1');
    assert.equal(alvo.length,12);assert.equal(res.cadastro.desvioAlterado.length,12);assert(res.cadastro.desvioAlterado.every(v=>v[0]==='PALM2.IMG'));
    res.palmeiras.forEach(v=>{assert.deepEqual(v.escala,[1,1]);if(v.tipo!=='PALM2.IMG')assert.equal(v.desvioReal,0);});
    alvo.forEach(v=>{assert(v.tronco[0]>=0&&v.tronco[1]<=48&&Math.abs(v.centroTronco-24)<=1);assert.deepEqual([...v.sobPortasOuAcessos,...v.sobPlacas],[]);});
    assert(res.aproximacoes.every(v=>Object.values(v.lados).every(l=>l==='barrado')));}
  }else throw Error('Modo desconhecido: '+modo);
  if(!medir)assert.deepEqual(erros,[]);res.navegador=await b.version();res.erros=erros;res.conferido=!medir;
 }finally{fs.writeFileSync(path.join(out,'resultado.json'),JSON.stringify(res,null,1)+'\n');console.log(JSON.stringify(res));await b.close();servidor.close();}
})().catch(e=>{console.error(e);servidor.close();process.exitCode=1;});
