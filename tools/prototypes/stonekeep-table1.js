// Tools-only adapter. Never registered in plugins.js or included in a player package.
window.addEventListener('load', async function () {
 'use strict';
 const c=window.__Table1Contract||await (await fetch('/__table1/contract.json')).json();
 let mode=false,selected=0,requestedMap=0,sheet=null;
 const copy=v=>JSON.parse(JSON.stringify(v)),name='!$__StonekeepTable1Technical';
 const session=()=>mode&&window.ArenaContinuation&&ArenaContinuation.labActive();
 const active=()=>session()&&window.$gameMap&&$gameMap.mapId()===c.sourceMapId&&$dataMap&&$dataMap.arenaTable1Prototype;
 const blocked=(x,y)=>c.cases.some(s=>s.blockedCells.some(p=>p[0]===x&&p[1]===y));
 function compile(map){
  if(map.arenaTable1Prototype)return map;
  if(map.events.length!==c.sourceEventSlots)throw Error('TABLE1: source map event slots changed');
  const m=copy(map),template=m.events[1].pages[0];
  m.displayName='PROTÓTIPO TÉCNICO TABLE1 · RAM';
  m.arenaTable1Prototype=true;m.arenaDecor=(m.arenaDecor||[]).concat(c.cases.map(s=>({id:s.id,renderOffset:c.image.renderOffset})));
  c.cases.forEach(s=>s.blockedCells.forEach((p,i)=>{
   const id=s.eventIds[i];if(m.events[id])throw Error('TABLE1: occupied temporary ID');
   const page=copy(template);
   page.conditions={actorId:1,actorValid:false,itemId:1,itemValid:false,selfSwitchCh:'A',selfSwitchValid:false,switch1Id:1,switch1Valid:false,switch2Id:1,switch2Valid:false,variableId:1,variableValid:false,variableValue:0};
   Object.assign(page,{priorityType:1,through:false,trigger:0,walkAnime:false,stepAnime:false,directionFix:true,moveType:0,image:{tileId:0,characterName:i?'':name,characterIndex:0,direction:2,pattern:0},list:[{code:0,indent:0,parameters:[]}]});
   m.events[id]={id,name:'TABLE1 técnico / '+s.id+(i?' / base leste':' / âncora oeste'),note:i?'Table1TechnicalBase:'+s.id:'ArenaScenery:'+s.id,x:p[0],y:p[1],pages:[page]};
  }));
  return m;
 }
 const mapLoad=DataManager.loadMapData;
 DataManager.loadMapData=function(id){requestedMap=id;return mapLoad.apply(this,arguments);};
 const onLoad=DataManager.onLoad;
 DataManager.onLoad=function(object){
  onLoad.apply(this,arguments);
  if(object===$dataMap&&requestedMap===c.sourceMapId&&session())$dataMap=compile(object);
 };
 const character=ImageManager.loadCharacter;
 ImageManager.loadCharacter=function(file,hue){
  // Retain this synthetic bitmap through scene teardown: the outgoing map can
  // request it after the disposable session has already been cleared. No disk
  // character path is registered and all ordinary names keep the native loader.
  if(file!==name)return character.apply(this,arguments);
  if(!sheet){
   sheet=new Bitmap(288,384);
   const src=ImageManager.loadBitmap('art/candidates/stonekeep-table1-v01/','table1-ew',0,false);
   src.addLoadListener(()=>{for(let y=0;y<4;y++)for(let x=0;x<3;x++)sheet.blt(src,0,0,96,96,x*96,y*96);});
  }
  return sheet;
 };
 function freeze(){if(active())$arenaStonekeepWhole.encounters.entries.forEach(s=>{const e=$gameMap.event(s.eventId);if(e)e._locked=true;});}
 function hydrate(){
  if(!active())return;
  c.cases.forEach(s=>s.eventIds.forEach(id=>{if(!$gameMap.event(id))$gameMap._events[id]=new Game_Event(c.sourceMapId,id);}));
 }
 function repair(){
  P.lastRepair=null;if(!active()||!blocked($gamePlayer.x,$gamePlayer.y))return;
  const from=[$gamePlayer.x,$gamePlayer.y];let to=null;
  [2,4,6,8].some(d=>{
   const x=$gameMap.xWithDirection(from[0],d),y=$gameMap.yWithDirection(from[1],d);
   if(!blocked(x,y)&&$gamePlayer.canPass(from[0],from[1],d)&&[2,4,6,8].every(side=>$gameMap.isPassable(x,y,side))){to=[x,y];return true;}return false;
  });
  if(!to)throw Error('TABLE1: no legal adjacent floor; RAM fixture preserved');
  $gamePlayer.locate(...to);$gameTemp.clearDestination();P.lastRepair={from,to};
 }
 const loaded=Scene_Map.prototype.onMapLoaded;
 Scene_Map.prototype.onMapLoaded=function(){
  if(active()&&!$gamePlayer.isTransferring())hydrate();
  loaded.apply(this,arguments);
  if(active()){freeze();repair();}
 };
 const update=Scene_Map.prototype.update;
 Scene_Map.prototype.update=function(){
  freeze();update.apply(this,arguments);
  if(active()){
   if(!this._table1Label){this._table1Label=new Sprite(new Bitmap(Graphics.width,34));this._table1Label.x=0;this._table1Label.y=8;this.addChild(this._table1Label);}
   const text='TÉCNICO / TABLE1 / RAM · '+c.cases[selected].label+' · MIF('+c.cases[selected].original.join(',')+')';
   if(this._table1LabelText!==text){this._table1LabelText=text;const b=this._table1Label.bitmap;b.clear();b.fillRect(0,0,Graphics.width,34,'rgba(15,20,25,.9)');b.fontSize=17;b.drawText(text,8,0,Graphics.width-16,34,'center');}
  }
 };
 const title=Scene_Title.prototype.start;
 Scene_Title.prototype.start=function(){mode=false;title.apply(this,arguments);};
 const P=window.StonekeepTable1Prototype={
  contract:c,lastRepair:null,active,
  start:function(){
   if(!ArenaDebugHub.enabled())return false;
   mode=true;selected=0;
   const [x,y]=c.cases[0].logical;
   const ok=ArenaContinuation.previewArrival({id:'technical.table1.arrival',mapId:15,x:x-1,y:y-1,direction:2},true);
   if(!ok)mode=false;return ok;
  },
  at:function(index){
   if(!active()||!(SceneManager._scene instanceof Scene_Map)||$gameMap.isEventRunning()||$gamePlayer.isTransferring())return false;
   selected=index;const [x,y]=c.cases[index].logical;$gameTemp.clearDestination();$gamePlayer.locate(x,y-1);$gamePlayer.setDirection(2);$gamePlayer.center(x,y);return true;
  },
  store:function(){return active()&&ArenaContinuation.memorySave();},
  load:function(){if(!active()||!ArenaContinuation.memoryLoad())return false;SceneManager.goto(Scene_Map);return true;},
  reenter:function(){if(!active())return false;const [x,y]=c.cases[selected].logical;$gamePlayer.reserveTransfer(15,x,y-1,2,0);SceneManager.goto(Scene_Map);return true;},
  leave:function(){if(session())ArenaContinuation.leaveLab();},
  compileForTest:compile
 };
 ArenaDebugHub.register({symbol:'stonekeepTable1Prototype',name:'Stonekeep · TABLE1 aprovada / protótipo RAM',category:'campaign',description:'Cinco colocações técnicas; imagem aprovada, contrato de colisão em avaliação. Sem distribuição na campanha.',saving:'Somente RAM · slots bloqueados'},P.start);
 const panel=document.createElement('div');panel.id='table1-tools';panel.style.cssText='position:fixed;top:0;left:0;right:0;z-index:9999;background:#151c23;color:white;padding:5px;font:13px sans-serif;text-align:center';
 const controls=[['Entrar TABLE1 RAM',P.start],...c.cases.map((s,i)=>[(i+1)+' '+s.label,()=>P.at(i)]),['Guardar RAM',P.store],['Carregar RAM',P.load],['Reentrar',P.reenter],['Título',P.leave]];
 controls.forEach(([text,fn],i)=>{const b=document.createElement('button');b.textContent=text;b.style.margin='2px';b.onclick=()=>fn();b.dataset.entry=i===0?'1':'0';panel.appendChild(b);});
 document.body.appendChild(panel);
 setInterval(()=>{panel.style.display=ArenaDebugHub.enabled()?'block':'none';panel.querySelectorAll('button').forEach(b=>b.disabled=b.dataset.entry==='1'?!ArenaDebugHub.enabled():!active());},150);
});
