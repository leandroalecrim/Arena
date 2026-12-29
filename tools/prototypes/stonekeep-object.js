// Tools-only generalization of the TABLE1 RAM adapter fb5a632. Not a game plugin.
window.addEventListener('load',function(){
 'use strict';
 const c=window.__StonekeepObjectContract,name='!__StonekeepObjectTechnical';
 if(!c||c.schemaVersion!==1)throw Error('Missing technical object contract');
 let mode=false,selected=0,requestedMap=0,bitmap=null;
 const copy=v=>JSON.parse(JSON.stringify(v));
 const session=()=>mode&&window.ArenaContinuation&&ArenaContinuation.labActive();
 const active=()=>session()&&window.$gameMap&&$gameMap.mapId()===c.sourceMapId&&$dataMap&&$dataMap.arenaObjectPrototype===c.kind;
 const blocked=(x,y)=>c.cases.some(s=>s.blockedCells.some(p=>p[0]===x&&p[1]===y));
 function compile(source){
  if(source.arenaObjectPrototype===c.kind)return source;
  if(source.events.length!==c.sourceEventSlots)throw Error('Technical prototype: source event slots changed');
  const m=copy(source),template=m.events[1].pages[0];m.arenaObjectPrototype=c.kind;m.displayName='PROTÓTIPO TÉCNICO '+c.kind+' / RAM';
  c.cases.forEach(s=>s.blockedCells.forEach((p,i)=>{
   const id=s.eventIds[i];if(m.events[id])throw Error('Occupied temporary event ID');
   const pg=copy(template);pg.conditions={actorId:1,actorValid:false,itemId:1,itemValid:false,selfSwitchCh:'A',selfSwitchValid:false,switch1Id:1,switch1Valid:false,switch2Id:1,switch2Valid:false,variableId:1,variableValid:false,variableValue:0};
   Object.assign(pg,{priorityType:1,through:false,trigger:0,walkAnime:false,stepAnime:false,directionFix:true,moveType:0,image:{tileId:0,characterName:id===s.visualEventId?name:'',characterIndex:0,direction:2,pattern:0},list:[{code:0,indent:0,parameters:[]}]});
   const e={id,name:c.kind+' técnico / '+s.id+' / '+i,note:'StonekeepObjectTechnical:'+s.id+':'+i,x:p[0],y:p[1],pages:[pg]};DataManager.extractMetadata(e);m.events[id]=e;
  }));return m;
 }
 const loadMap=DataManager.loadMapData;DataManager.loadMapData=function(id){requestedMap=id;return loadMap.apply(this,arguments);};
 const onLoad=DataManager.onLoad;DataManager.onLoad=function(o){onLoad.apply(this,arguments);if(o===$dataMap&&requestedMap===c.sourceMapId&&session())$dataMap=compile(o);};
 const character=ImageManager.loadCharacter;ImageManager.loadCharacter=function(file,hue){
  if(file!==name)return character.apply(this,arguments);
  // Retain through teardown as in TABLE1's isolation fix; never request a fake PNG.
  if(!bitmap){const at=c.approvedAsset.lastIndexOf('/');bitmap=ImageManager.loadBitmap(c.approvedAsset.slice(0,at+1),c.approvedAsset.slice(at+1,-4),0,false);}return bitmap;
 };
 const technical=s=>s._character instanceof Game_Event&&s._character.characterName()===name;
 const width=Sprite_Character.prototype.patternWidth,height=Sprite_Character.prototype.patternHeight,frame=Sprite_Character.prototype.updateCharacterFrame;
 Sprite_Character.prototype.patternWidth=function(){return technical(this)?c.image.cell[0]:width.apply(this,arguments);};
 Sprite_Character.prototype.patternHeight=function(){return technical(this)?c.image.cell[1]:height.apply(this,arguments);};
 Sprite_Character.prototype.updateCharacterFrame=function(){
  if(!technical(this))return frame.apply(this,arguments);
  if(!this.bitmap||!this.bitmap.isReady()){this.setFrame(0,0,0,0);return;}
  if(this.bitmap.width!==c.image.cell[0]||this.bitmap.height!==c.image.cell[1])throw Error('Approved image dimensions changed');
  if(this._upperBody)this._upperBody.visible=false;if(this._lowerBody)this._lowerBody.visible=false;this.setFrame(0,0,...c.image.cell);
 };
 function freeze(){if(active())$arenaStonekeepWhole.encounters.entries.forEach(s=>{const e=$gameMap.event(s.eventId);if(e)e._locked=true;});}
 function hydrate(){if(active())c.cases.forEach(s=>s.eventIds.forEach(id=>{if(!$gameMap.event(id))$gameMap._events[id]=new Game_Event(c.sourceMapId,id);}));}
 function repair(){
  P.lastRepair=null;if(!active()||!blocked($gamePlayer.x,$gamePlayer.y))return;
  const from=[$gamePlayer.x,$gamePlayer.y],owner=c.cases.find(s=>s.blockedCells.some(p=>p[0]===from[0]&&p[1]===from[1]));let to=null;
  const key=p=>p.join(),reachable=new Set([key(owner.arrival)]),queue=[owner.arrival];
  for(let i=0;i<queue.length;i++)for(const d of [2,4,6,8]){
   const at=queue[i],x=$gameMap.xWithDirection(at[0],d),y=$gameMap.yWithDirection(at[1],d),k=key([x,y]);
   if(Math.abs(x-owner.logical[0])>4||Math.abs(y-owner.logical[1])>4||reachable.has(k)||blocked(x,y)||!$gamePlayer.canPass(at[0],at[1],d))continue;
   reachable.add(k);queue.push([x,y]);
  }
  [2,4,6,8].some(d=>{const x=$gameMap.xWithDirection(from[0],d),y=$gameMap.yWithDirection(from[1],d);if(!blocked(x,y)&&reachable.has(key([x,y]))&&$gamePlayer.canPass(...from,d)&&[2,4,6,8].every(side=>$gameMap.isPassable(x,y,side))){to=[x,y];return true;}return false;});
  if(!to)throw Error('No legal adjacent floor; RAM fixture retained');$gamePlayer.locate(...to);$gameTemp.clearDestination();P.lastRepair={from,to,arrival:owner.arrival,reachableFromArrival:true,method:'one native legal adjacent step, destination connected locally to case arrival'};
 }
 const loaded=Scene_Map.prototype.onMapLoaded;Scene_Map.prototype.onMapLoaded=function(){if(active()&&!$gamePlayer.isTransferring())hydrate();loaded.apply(this,arguments);if(active()){freeze();repair();}};
 const update=Scene_Map.prototype.update;Scene_Map.prototype.update=function(){freeze();update.apply(this,arguments);if(active()){
  if(!this._objectLabel){this._objectLabel=new Sprite(new Bitmap(Graphics.width,34));this._objectLabel.y=8;this.addChild(this._objectLabel);}
  const text='TÉCNICO / '+c.kind+' / RAM · '+c.cases[selected].label+' · base3×1 EM AVALIAÇÃO';
  if(this._objectLabelText!==text){this._objectLabelText=text;const b=this._objectLabel.bitmap;b.clear();b.fillRect(0,0,Graphics.width,34,'rgba(15,20,25,.93)');b.fontSize=17;b.drawText(text,8,0,Graphics.width-16,34,'center');}
 }};
 const title=Scene_Title.prototype.start;Scene_Title.prototype.start=function(){mode=false;title.apply(this,arguments);};
 const P=window.StonekeepObjectPrototype={contract:c,lastRepair:null,active,
  start:function(){if(!ArenaDebugHub.enabled()||ArenaContinuation.labActive()||SceneManager.isSceneChanging())return false;mode=true;selected=0;const[x,y]=c.cases[0].arrival;const ok=ArenaContinuation.previewArrival({id:'technical.object.arrival',mapId:c.sourceMapId,x,y,direction:2},true);if(!ok)mode=false;return ok;},
  at:function(i){if(!active()||!(SceneManager._scene instanceof Scene_Map)||$gameMap.isEventRunning()||$gamePlayer.isTransferring()||!c.cases[i])return false;selected=i;const[x,y]=c.cases[i].arrival;$gameTemp.clearDestination();$gamePlayer.locate(x,y);$gamePlayer.setDirection(2);$gamePlayer.center(...c.cases[i].logical);return true;},
  inspect:function(side){
   if(!active()||!(SceneManager._scene instanceof Scene_Map)||$gameMap.isEventRunning()||$gamePlayer.isTransferring())return false;
   const s=c.cases[selected],d={norte:[0,-1,2],norte2:[0,-2,2],sul:[0,1,8],oeste:[-2,0,6],leste:[2,0,4]}[side];if(!d)return false;
   const x=s.logical[0]+d[0],y=s.logical[1]+d[1];
   if(blocked(x,y)||$gameMap.regionId(x,y)!==4||![2,4,6,8].every(k=>$gameMap.isPassable(x,y,k))||$gameMap.eventsXyNt(x,y).some(e=>e.isNormalPriority()))return false;
   $gameTemp.clearDestination();$gamePlayer.locate(x,y);$gamePlayer.setDirection(d[2]);$gamePlayer.center(...s.logical);P.inspection=side;return true;
  },
  store:()=>active()&&ArenaContinuation.memorySave(),
  load:function(){if(!active()||!ArenaContinuation.memoryLoad())return false;SceneManager.goto(Scene_Map);return true;},
  reenter:function(){if(!active())return false;const[x,y]=c.cases[selected].arrival;$gamePlayer.reserveTransfer(c.sourceMapId,x,y,2,0);SceneManager.goto(Scene_Map);return true;},
  leave:function(){if(session())ArenaContinuation.leaveLab();},compileForTest:compile
 };
 ArenaDebugHub.register({symbol:'stonekeepObjectPrototype',name:'Stonekeep · '+c.kind+' / protótipo RAM',category:'campaign',description:'Imagem/proporções aprovadas; base3×1 em avaliação. Casos RAM, sem distribuição na campanha.',saving:'Somente RAM · slots bloqueados'},P.start);
 const panel=document.createElement('div');panel.id='object-prototype-tools';panel.style.cssText='display:none;position:fixed;top:0;left:0;right:0;z-index:9999;background:#151c23;color:white;padding:5px;font:13px sans-serif;text-align:center';
 [['Entrar '+c.kind+' RAM',P.start],...c.cases.map((s,i)=>[(i+1)+' '+s.label,()=>P.at(i)]),...['norte','norte2','sul','oeste','leste'].map(side=>[side+' (inspeção)',()=>P.inspect(side)]),['Guardar RAM',P.store],['Carregar RAM',P.load],['Reentrar',P.reenter],['Título',P.leave]].forEach(([text,fn],i)=>{const b=document.createElement('button');b.textContent=text;b.style.margin='2px';b.onclick=()=>fn();b.dataset.entry=i===0?'1':'0';panel.appendChild(b);});document.body.appendChild(panel);
 setInterval(()=>{panel.style.display=ArenaDebugHub.enabled()?'block':'none';panel.querySelectorAll('button').forEach(b=>b.disabled=b.dataset.entry==='1'?!ArenaDebugHub.enabled()||ArenaContinuation.labActive():!active());},150);
});
