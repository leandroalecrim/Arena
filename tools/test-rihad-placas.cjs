// Focal: posição das seis placas de Rihad (R3). Chrome isolado, sessão em RAM, sem saves.
// Uso: node tools/test-rihad-placas.cjs <pasta de saída> [--antes]
// --antes serve mapa e plugin do commit de origem e só registra; sem ele, as expectativas são conferidas.
// --material-base b572191 verifies only the authorized material changes before historical comparison.
// Requer Playwright e sharp em NODE_PATH.
const fs=require('fs'),path=require('path'),http=require('http'),cp=require('child_process'),assert=require('assert/strict'),{isDeepStrictEqual:igual}=require('util');
const R=path.resolve(__dirname,'..'),BASE='f21bbc86e0b3a495b9c9bd606a9ce0c3521c8ca1',antes=process.argv.includes('--antes');
const out=path.resolve(process.argv[2]||path.join(R,'tmp/rihad-placas')),base=f=>cp.execFileSync('git',['show',BASE+':'+f],{cwd:R,maxBuffer:60e6});
const materialArg=process.argv.indexOf('--material-base'),materialBase=materialArg>=0?process.argv[materialArg+1]:null;
const troca=antes?Object.fromEntries(['data/Map009.json','js/plugins/Arena_RihadDecor.js'].map(f=>[f,base(f)])):{};
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'},tecla={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'};
const servidor=http.createServer((q,r)=>{const n=decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html').slice(1),fim=(e,b)=>{r.writeHead(e?404:200,{'Content-Type':mime[path.extname(n)]||'application/octet-stream'});r.end(b);};
 troca[n]?fim(null,troca[n]):fs.readFile(path.join(R,n),fim);});

function estatico(){
 const novo=JSON.parse(fs.readFileSync(path.join(R,'data/Map009.json'))),velho=JSON.parse(base('data/Map009.json')),sem=m=>({...m,arenaDecorSigns:0});
 const comparison=materialBase?require('./rihad-material-correction.cjs').historicalMap(novo,materialBase):novo;
 const id=s=>[s.id,s.x,s.y,s.side,s.door,s.approach,s.atlas,s.module];
 return{restoDoMapaIgual:igual(sem(comparison),sem(velho)),identidadeDasPlacasIgual:igual(novo.arenaDecorSigns.map(id),velho.arenaDecorSigns.map(id)),
  tilesetsIguais:igual(JSON.parse(fs.readFileSync(path.join(R,'data/Tilesets.json'))),JSON.parse(base('data/Tilesets.json')))};
}

(async()=>{
 fs.mkdirSync(out,{recursive:true});const res={estado:antes?'antes':'depois',base:BASE,materialBase,estatico:estatico()};
 await new Promise(k=>servidor.listen(0,'127.0.0.1',k));
 const{chromium}=require('playwright'),sharp=require('sharp'),b=await chromium.launch({channel:'chrome',headless:true});
 try{
  const p=await(await b.newContext({viewport:{width:1100,height:850},hasTouch:true})).newPage(),erros=[],cdp=await p.context().newCDPSession(p);
  p.on('pageerror',e=>erros.push(e.message));p.setDefaultTimeout(20000);await p.goto('http://127.0.0.1:'+servidor.address().port+'/');
  await p.waitForFunction(()=>window.ArenaRihadDecor&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  await p.evaluate(()=>ArenaRihad.preview());
  const pronto=id=>p.waitForFunction(id=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gameMap.mapId()===id&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove(),id);
  await pronto(9);assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false,'A sessão deve bloquear saves');
  const por=(x,y,d,legendas)=>p.evaluate(([x,y,d,l])=>{$gameMap.events().forEach(e=>e._waitCount=99999);$gameTemp.clearDestination();$gamePlayer.locate(x,y);$gamePlayer.setDirection(d);
   const s=SceneManager._scene;[s._rihadMarkers,s._courtLabels].forEach(v=>{if(v)v.renderable=!!l;});},[x,y,d,legendas]);
  const passos={2:[0,1],4:[-1,0],6:[1,0],8:[0,-1]},placas=await p.evaluate(()=>$dataMap.arenaDecorSigns);
  // Recorte 1:1 com o módulo inteiro e a rua; nenhum pixel do jogo é editado.
  const recorte=async s=>{await p.waitForFunction(()=>ImageManager.isReady());await p.waitForTimeout(150);
   const c=await p.evaluate(s=>{const e=$dataMap.arenaArchitectureEntries.find(e=>e.x===s.door[0]&&e.y===s.door[1]);return[$gameMap.adjustX(e.rect[0])*48,$gameMap.adjustY(e.rect[1])*48];},s),g=await p.locator('#GameCanvas').screenshot();
   return sharp(g).extract({left:Math.round(c[0])-24,top:Math.round(c[1])-24,width:240,height:240}).png().toBuffer();};
  // Fim da tentativa: outra área, mensagem ou parado.
  const fim=async()=>{await p.waitForFunction(()=>$gameMap.mapId()!==9||$gameMessage.isBusy(),null,{timeout:1300}).catch(()=>{});
   if(await p.evaluate(()=>$gamePlayer.isTransferring()||$gameMap.mapId()!==9))await pronto(18);
   const v=await p.evaluate(()=>({mapa:$gameMap.mapId(),celula:[$gamePlayer.x,$gamePlayer.y],mensagem:$gameMessage.allText()}));
   if(v.mapa!==9){await p.evaluate(()=>$gamePlayer.reserveTransfer(9,316,42,4,0));await pronto(9);}
   else if(v.mensagem){for(let i=0;i<12&&await p.evaluate(()=>$gameMessage.isBusy()||$gameMap.isEventRunning());i++){await p.keyboard.press('Enter',{delay:90});await p.waitForTimeout(200);}await pronto(9);}
   return v;};
  res.placas=[];const quadros=[];
  for(const s of placas){
   const[ax,ay]=s.approach,d=10-s.side,[lx,ly]=passos[s.side],longe=[ax+lx,ay+ly];
   await por(ax,ay,d);const parado=await recorte(s);
   // Retângulos em px do mapa, medidos nos pixels opacos dos sprites em cena.
   const m=await p.evaluate(s=>{const ss=SceneManager._scene._spriteset,t=ss._tilemap.children.find(c=>c._mount&&c._mount.id===s.id),e=$dataMap.arenaArchitectureEntries.find(e=>e.x===s.door[0]&&e.y===s.door[1]);
    const ox=-$gameMap.adjustX(0)*48,oy=-$gameMap.adjustY(0)*48,rx=e.rect[0]*48,ry=e.rect[1]*48,g=ArenaRihadArchitecture.geometry(e),ext=q=>[Math.min(...q.map(v=>v[0])),Math.min(...q.map(v=>v[1])),Math.max(...q.map(v=>v[0])),Math.max(...q.map(v=>v[1]))];
    const pix=(c,f,x,y)=>{const a=c.getImageData(f.x,f.y,f.width,f.height).data,l=[];for(let j=0;j<f.height;j++)for(let i=0;i<f.width;i++)if(a[(j*f.width+i)*4+3]>128)l.push([x+i,y+j]);return l;};
    t.update();const P=pix(t.bitmap._context,{x:0,y:0,width:48,height:48},Math.round(t.x+ox-rx),Math.round(t.y+oy-ry)),caixa=l=>[Math.min(...l.map(v=>v[0])),Math.min(...l.map(v=>v[1])),Math.max(...l.map(v=>v[0]))+1,Math.max(...l.map(v=>v[1]))+1];
    const c=ss._characterSprites.find(c=>c._character===$gamePlayer);c.update();const f=c._frame,J=new Set(pix(c.bitmap._context,f,Math.round(c.x+ox-rx-f.width/2),Math.round(c.y+oy-ry-f.height)).map(String));
    const dentro=(q,[x,y])=>{x+=.5;y+=.5;let k=false;for(let i=0,j=3;i<4;j=i++){const[a,b]=q[i],[u,v]=q[j];if((b>y)!==(v>y)&&x<(u-a)*(y-b)/(v-b)+a)k=!k;}return k;};
    const vao=ext(g.frame),em=(r,[x,y])=>x>=r[0]&&x<r[2]&&y>=r[1]&&y<r[3],ap=[s.approach[0]*48-rx,s.approach[1]*48-ry],pc=l=>Math.round(P.filter(l).length/P.length*100),sup=P.filter(v=>v[0]<P.reduce((a,v)=>Math.min(a,v[0]),1e9)+6);
    return{caixa:caixa(P),pixels:P.length,vao,face:g.face,z:t.z,naFace:pc(v=>dentro(g.face,v)&&!em(vao,v)),suporteNaFace:Math.round(sup.filter(v=>dentro(g.face,v)&&!em(vao,v)).length/sup.length*100),
     noVao:pc(v=>em(vao,v)),naAproximacao:pc(v=>em([ap[0],ap[1],ap[0]+48,ap[1]+48],v)),naRua:pc(v=>$gameMap.regionId(Math.floor((v[0]+rx)/48),Math.floor((v[1]+ry)/48))===4),sobPersonagem:pc(v=>J.has(String(v)))};},s);
   // Mesma medida com o personagem na célula de rua vizinha, diante da placa.
   const viz=s.side===2?[ax+1,ay]:[ax,ay+1];await por(...viz,d);await p.waitForTimeout(60);
   m.vizinha={celula:viz,livre:await p.evaluate(([x,y])=>$gameMap.isPassable(x,y,2)&&$gameMap.isPassable(x,y,8),viz)};const vizinho=await recorte(s);
   await por(...(s.side===2?[ax-2,ay]:[ax+2,ay]),d);const livre=await recorte(s);
   await por(ax,ay,d,true);const legenda=await recorte(s);quadros.push([livre,parado,vizinho,legenda]);
   const r={id:s.id,ponto:[s.x,s.y],face:s.side===2?'sul':'leste',porta:s.door,aproximacao:s.approach,medidas:m};
   // Aproximação real de uma célula antes e nova pressão contra a porta.
   await por(...longe,d);await p.keyboard.press(tecla[d],{delay:85});await p.waitForTimeout(400);r.teclado={aproximou:await p.evaluate(()=>[$gamePlayer.x,$gamePlayer.y])};
   await p.keyboard.press(tecla[d],{delay:85});await p.waitForTimeout(350);if(!await p.evaluate(()=>$gameMessage.isBusy()||$gamePlayer.isTransferring()||$gameMap.mapId()!==9))await p.keyboard.press('Enter',{delay:90});Object.assign(r.teclado,await fim());
   for(const modo of['clique','toque']){await por(...longe,d);await p.waitForTimeout(80);
    const c=await p.evaluate(([x,y])=>{const r=Graphics._canvas.getBoundingClientRect();return[r.x+($gameMap.adjustX(x)*48+24)*r.width/Graphics.width,r.y+($gameMap.adjustY(y)*48+24)*r.height/Graphics.height];},s.door);
    if(modo==='clique')await p.mouse.click(...c,{delay:85});else{await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:c[0],y:c[1]}]});await p.waitForTimeout(90);await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});}
    r[modo]=await fim();}
   res.placas.push(r);
  }
  // Colunas: seis placas. Linhas: livre, diante da porta, diante da placa, com legendas do jogo.
  const folha=(l,n)=>sharp({create:{width:6*244-4,height:n*244-4,channels:3,background:'#fff'}}).composite(l).png({palette:true});
  await folha(quadros.flatMap((q,i)=>q.map((input,j)=>({input,left:i*244,top:j*244}))),4).toFile(path.join(out,res.estado+'-1x.png'));
  for(const[n,i]of[['leste',0],['sul',2]])await sharp(await sharp({create:{width:484,height:240,channels:3,background:'#fff'}}).composite([{input:quadros[i][0],left:0,top:0},{input:quadros[i][1],left:244,top:0}]).png().toBuffer()).resize(1452,720,{kernel:'nearest'}).png({palette:true}).toFile(path.join(out,res.estado+'-'+n+'-3x.png'));
  res.navegador=await b.version();res.erros=erros;
  if(!antes){assert.deepEqual(erros,[]);assert(Object.values(res.estatico).every(Boolean),'Diff fora do recorte');assert.equal(res.placas.length,6);
   for(const r of res.placas){const m=r.medidas;assert.deepEqual([m.noVao,m.naAproximacao,m.naRua,m.sobPersonagem],[0,0,0,0],r.id);assert(m.vizinha.livre);
    assert(m.naFace>=55&&m.suporteNaFace>=80&&m.caixa[r.face==='sul'?3:2]<=144,r.id+' fora da face');assert.equal(r.face==='sul'?m.caixa[0]:m.caixa[1],r.face==='sul'?m.vao[2]:m.vao[3],r.id+' junto ao batente');
    assert.deepEqual(r.teclado.aproximou,r.aproximacao);for(const k of['teclado','clique','toque'])assert(r.id==='inn.sign'?r[k].mapa===18:r[k].mapa===9&&String(r[k].celula)===String(r.aproximacao),r.id+' '+k);}
  }res.conferido=!antes;
 }finally{fs.writeFileSync(path.join(out,res.estado+'.json'),JSON.stringify(res,null,1)+'\n');await b.close();servidor.close();}
 for(const r of res.placas)console.log(res.estado,r.id,JSON.stringify(r.medidas),JSON.stringify([r.teclado,r.clique,r.toque]));console.log(res.estatico,res.erros);
})().catch(e=>{console.error(e);servidor.close();process.exitCode=1;});
