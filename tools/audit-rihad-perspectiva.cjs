// Auditoria focal do exterior de Rihad: só leitura do projeto, sessão em RAM.
// Uso: node tools/audit-rihad-perspectiva.cjs <pasta de saída>
// Requer Playwright e sharp em NODE_PATH e o Chrome instalado. Não altera dados nem saves.
const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const R=path.resolve(__dirname,'..'),out=path.resolve(process.argv[2]||path.join(R,'tmp/auditoria-rihad'));
const read=f=>JSON.parse(fs.readFileSync(path.join(R,f),'utf8'));
const map=read('data/Map009.json'),flags=read('data/Tilesets.json')[map.tilesetId].flags,W=map.width,H=map.height,N=W*H;
const pass=(x,y,d)=>{if(x<0||y<0||x>=W||y>=H)return false;const bit=1<<(d/2-1);
 for(const z of[3,2,1,0]){const f=flags[map.data[z*N+y*W+x]];if(!(f&16))return!(f&bit);}return false;};
const open=(x,y)=>[2,4,6,8].every(d=>pass(x,y,d)),region=(x,y)=>map.data[5*N+y*W+x];
const step={2:[0,1],4:[-1,0],6:[1,0],8:[0,-1]};

function estatico(){
 const base=new Set(map.arenaDecorBlocked.map(String)),r={mapa:[W,H],semDivergencia:0,divergencias:[]};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const esperado=region(x,y)===4&&!base.has(x+','+y);
  if(open(x,y)===esperado)r.semDivergencia++;else r.divergencias.push([x,y]);
 }
 // Interação: cada porta só pode ter a célula de aproximação cadastrada livre.
 r.acessoErrado=map.arenaArchitectureEntries.filter(e=>{
  const livres=[2,4,6,8].filter(d=>open(e.x+step[d][0],e.y+step[d][1]));
  return livres.length!==1||livres[0]!==e.side||String(e.approach)!==String([e.x+step[e.side][0],e.y+step[e.side][1]]);
 }).map(e=>e.id);
 // Família do material do módulo contra a parede sólida em volta do módulo.
 const inicio=272,fam=t=>t>=inicio&&t<inicio+9*12?Math.floor((t-inicio)/9):null,cont={2:{},4:{},6:{},8:{}};
 for(const e of map.arenaArchitectureEntries){const q=e.rect,propria=fam(e.upper),viz=[];
  for(let y=q[1]-1;y<=q[3];y++)for(let x=q[0]-1;x<=q[2];x++){
   if(x>=q[0]&&x<q[2]&&y>=q[1]&&y<q[3]||region(x,y)!==1)continue;
   const f=fam(map.data[y*W+x]);if(f!==null)viz.push(f);}
  const k=viz.every(f=>f===propria)?'igual':viz.some(f=>f===propria)?'misto':'diferente';
  cont[e.side][k]=(cont[e.side][k]||0)+1;}
 r.familiaDoModulo={familias:[...new Set(map.arenaArchitectureEntries.map(e=>e.upper))],porLado:cont};
 const linhas=read('doc/mapas/RIHAD_MATERIAIS_M02.json').rows.join('');
 r.planoDeMateriais={celulasComMarcadorA:[...linhas].filter(c=>c==='a').length,portas:map.arenaArchitectureEntries.length};
 // Placas: retângulo desenhado (mesma conta do plugin) contra o vão e a célula de aproximação.
 r.placas=map.arenaDecorSigns.map(s=>{
  const x=s.side===6?s.x*48+48-s.inset:s.x*48,y=(s.y*48)-s.height,[dx,dy]=s.door,[ax,ay]=s.approach;
  const cruza=(a,b)=>Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1]));
  const q=[x,y,x+48,y+48];
  return{id:s.id,lado:s.side,porta:s.door,retangulo:q,
   percentualSobreAproximacao:Math.round(cruza(q,[ax*48,ay*48,ax*48+48,ay*48+48])/2304*100),
   faixaVerticalDoVaoCoberta:s.side===6?Math.max(0,Math.min(q[3],dy*48+48)-Math.max(q[1],dy*48)):0};});
 return r;
}

const servidor=http.createServer((q,r)=>{
 const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));
 fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'Content-Type':{'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'}[path.extname(f)]||'application/octet-stream'});r.end(b);});
});
(async()=>{
 fs.mkdirSync(out,{recursive:true});const res={estatico:estatico()};
 await new Promise(k=>servidor.listen(0,'127.0.0.1',k));
 const {chromium}=require('playwright'),sharp=require('sharp'),b=await chromium.launch({channel:'chrome',headless:true});
 try{
  const p=await(await b.newContext({viewport:{width:1100,height:850}})).newPage(),erros=[];
  p.on('pageerror',e=>erros.push(e.message));p.setDefaultTimeout(30000);
  await p.goto('http://127.0.0.1:'+servidor.address().port+'/');
  await p.waitForFunction(()=>window.ArenaRihadDecor&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  await p.evaluate(()=>ArenaRihad.preview());
  const pronto=id=>p.waitForFunction(id=>SceneManager._scene instanceof Scene_Map&&SceneManager._sceneStarted&&!SceneManager.isSceneChanging()&&$gameMap.mapId()===id&&!$gamePlayer.isTransferring()&&$gamePlayer.canMove(),id);
  await pronto(9);assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false,'A sessão deve bloquear saves');
  const pos=()=>p.evaluate(()=>[$gameMap.mapId(),$gamePlayer.x,$gamePlayer.y]);
  const por=(x,y,d)=>p.evaluate(([x,y,d])=>{$gameMap.events().forEach(e=>e._waitCount=99999);$gameTemp.clearDestination();$gamePlayer.locate(x,y);$gamePlayer.setDirection(d);
   const s=SceneManager._scene;[s._rihadMarkers,s._courtLabels].forEach(v=>{if(v)v.renderable=false;});},[x,y,d]);
  const tecla={2:'ArrowDown',4:'ArrowLeft',6:'ArrowRight',8:'ArrowUp'};
  // Recorte ampliado 2x, sem interpolar, só para leitura; nenhum pixel do jogo é editado.
  const foto=async(n,w=384,h=288)=>{await p.waitForFunction(()=>ImageManager.isReady());await p.waitForTimeout(160);
   const c=await p.evaluate(()=>[$gamePlayer.screenX(),$gamePlayer.screenY()-24]),g=await p.locator('#GameCanvas').screenshot(),m=await sharp(g).metadata();
   const l=Math.max(0,Math.min(m.width-w,Math.round(c[0]-w/2))),t=Math.max(0,Math.min(m.height-h,Math.round(c[1]-h/2)));
   await sharp(g).extract({left:l,top:t,width:w,height:h}).resize(w*2,h*2,{kernel:'nearest'}).png({palette:true}).toFile(path.join(out,n+'.png'));};
  const passo=async(nome,x,y,d,arq)=>{await por(x,y,d);const antes=await pos();await p.keyboard.press(tecla[d],{delay:85});await p.waitForTimeout(380);
   const depois=await pos();if(arq)await foto(arq);return{nome,antes,tecla:tecla[d],depois,andou:String(antes)!==String(depois)};};
  res.navegador=await b.version();
  // Faixa inferior de 8 px opacos de cada adereço, em px relativos à célula lógica (0..48).
  res.apoioVisual=await p.evaluate(()=>{const r={},ss=SceneManager._scene._spriteset._characterSprites;
   $dataMap.arenaDecor.filter(d=>d.cells.length).forEach(d=>{const e=$gameMap.events().find(e=>e.event().note==='ArenaScenery:'+d.id);if(!e)return;
    const s=ss.find(s=>s._character===e);s.update();const f=s._frame,a=s.bitmap._context.getImageData(f.x,f.y,f.width,f.height).data,op=(x,y)=>a[(y*f.width+x)*4+3]>128;
    let fim=-1;for(let y=f.height-1;y>=0&&fim<0;y--)for(let x=0;x<f.width;x++)if(op(x,y)){fim=y;break;}
    let x0=1e9,x1=-1;for(let y=fim-7;y<=fim;y++)for(let x=0;x<f.width;x++)if(op(x,y)){x0=Math.min(x0,x);x1=Math.max(x1,x+1);}
    const o=24-f.width/2+(d.renderOffset||[0])[0],k=[o+x0,o+x1].join('..');r[d.type]=r[d.type]||{base:d.cells.map(c=>[c[0]-d.x,c[1]-d.y]),faixasX:{}};r[d.type].faixasX[k]=(r[d.type].faixasX[k]||0)+1;});return r;});
  res.palmeira=[await passo('entra pela direita, na célula onde o tronco aparece',365,9,4,'palmeira-celula-do-tronco'),
   await passo('segue para a célula cadastrada',364,9,4),await passo('entra pela esquerda, na célula sem tronco',362,9,6,'palmeira-celula-vazia')];
  res.fonte=[];for(const[x,y,d]of[[351,175,2],[353,176,4],[351,178,8],[350,176,6]])res.fonte.push(await passo('fonte (351,177)',x,y,d,d===8?'fonte-sul':null));
  for(const[n,x,y,d]of[['placa-leste-aproximacao',314,42,4],['placa-leste-livre',316,42,4],['placa-sul',336,65,8],['toldo-sul-366',366,68,8],
   ['modulo-sul',354,32,8],['modulo-leste',308,21,4],['modulo-oeste',322,21,6],['modulo-norte',351,52,2]]){await por(x,y,d);await foto(n,384,n.includes("-sul")?400:288);}
  await por(357,383,6);await foto('portao-frente',480,288);
  res.portao=[await passo('atravessa a folha esquerda',358,384,6,'portao-folha-atravessada'),await passo('atravessa a folha direita',362,384,4),await passo('passa para trás do portão',359,384,2,'portao-atras')];
  await por(360,385,8);const antes=await pos();await p.keyboard.press('ArrowUp',{delay:85});await pronto(11);res.portao.push({nome:'aciona a corte por trás, andando para o norte',antes,tecla:'ArrowUp',depois:await pos(),andou:true});
  res.erros=erros;fs.writeFileSync(path.join(out,'medicoes.json'),JSON.stringify(res,null,1)+'\n');console.log(JSON.stringify(res));
 }finally{await b.close();servidor.close();}
})().catch(e=>{console.error(e);servidor.close();process.exitCode=1;});
