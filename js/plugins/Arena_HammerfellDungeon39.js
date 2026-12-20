/*:
 * @plugindesc v0.1.0 Piloto opcional: dungeon 39 de Hammerfell, somente em sessão RAM.
 * @author Claude
 * @help Após DebugHub, Continuation, Encounters, Dungeon e CampaignConfig.
 * Map026 e ArenaHammerfellDungeon39.json são gerados por
 * tools/build-hammerfell-dungeon39.cjs. Acesso: Testes / Debug.
 * Não registra destino, quest, recompensa, ponto de descanso ou save normal.
 * Doc: doc/HAMMERFELL_DUNGEON39_PILOTO.md.
 */
var ArenaHammerfellDungeon39;
(function(){'use strict';
 DataManager._databaseFiles.push({name:'$arenaHammerfellDungeon39',src:'ArenaHammerfellDungeon39.json'});
 var registered=false,loaded=DataManager.isDatabaseLoaded;
 function c(){return $arenaHammerfellDungeon39;}
 function active(){return !!(window.$gameMap&&$gameMap.mapId()===c().mapId&&ArenaContinuation.labActive());}
 function neutral(){Input.clear();TouchInput.clear();$gameTemp.clearDestination();$gameTemp._arenaNarrativeFence={until:Date.now()+180};}
 function idle(){return active()&&!$gameParty.inBattle()&&!$gamePlayer.isTransferring()&&!$gameMessage.isBusy();}
 DataManager.isDatabaseLoaded=function(){
  if(!loaded.apply(this,arguments))return false;
  if(!registered){
   var v=c();
   if(!v||v.schemaVersion!==1||!$dataMapInfos[v.mapId]||!$dataTilesets[v.tilesetId]||v.entry.mapId!==v.mapId||v.encounters.mapId!==v.mapId||v.encounters.areaId!==v.areaId||
    !v.encounters.entries.every(function(e){return $dataTroops[e.troopId]&&v.encounters.mapVisuals[e.enemyId]&&$arenaPursuit.species[e.enemyId]&&$arenaBattle.enemies[e.enemyId]&&$arenaBattleMotion.enemies[e.enemyId];}))
    throw Error('Dungeon 39: configuração inválida. Reconstrua com tools/build-hammerfell-dungeon39.cjs.');
   ArenaDungeon.registerSwimming(v.mapId,v.swimming);
   ArenaDungeon.registerDoors(v.mapId,{mapId:v.mapId,doors:v.doors,doorAnimationFrames:v.doorAnimationFrames});
   registered=true;
  }
  return true;
 };
 ArenaHammerfellDungeon39={active:active,
  start:function(){return ArenaDebugHub.enabled()&&ArenaContinuation.previewArrival(c().entry,true);},
  door:function(id){
   if(!idle())return false;
   var d=ArenaDungeon.door(id),dx=Math.abs($gamePlayer.x-d.center[0]),dy=Math.abs($gamePlayer.y-d.center[1]);
   if(!(d.axis==='east-west'?dx===2&&dy<=1:dy===2&&dx<=1)){$gameMessage.add('Aproxime-se pelo lado do vão da porta.');return false;}
   if($gameMap._arenaDoorTransitions&&$gameMap._arenaDoorTransitions[id])return false;
   var result=ArenaDungeon.toggleDoor(id);
   if(!result)$gameMessage.add('O vão ou a área de movimento da porta está ocupado.');
   return result;
  },
  exit:function(){
   if(!idle())return false;
   $gameMessage.add('A escada leva para fora da dungeon.\nEncerrar esta sessão técnica?');
   $gameMessage.setChoices(['Continuar explorando','Sair para o título'],0,0);
   $gameMessage.setChoiceCallback(function(n){if(n===1)ArenaHammerfellDungeon39.leave();});
   return true;
  },
  point:function(index){
   var p=c().points[index];if(!p||!idle())return false;
   var x=p.position[0],y=p.position[1];
   if($gameMap.eventsXyNt(x,y).some(function(e){return e.isNormalPriority();}))return false;
   neutral();$gamePlayer.locate(x,y);$gamePlayer.center(x,y);$gamePlayer.refreshBushDepth();return true;
  },
  store:function(){return active()&&ArenaContinuation.memorySave();},
  load:function(){if(!active()||!ArenaContinuation.memoryLoad())return false;neutral();SceneManager.goto(Scene_Map);return true;},
  // Arena_Continuation discards the session when the title starts. Replacing the
  // game objects earlier would break the map scene that is still on screen.
  leave:function(){if(!active())return false;neutral();SceneManager.clearStack();SceneManager.goto(Scene_Title);return true;}
 };
 // The pilot is not a campaign area: the registry stays frozen and answers
 // for this map only while the disposable session is running on it.
 var forMap=ArenaCampaignConfig.forMap,encounters=ArenaCampaignConfig.encounters;
 ArenaCampaignConfig.forMap=function(mapId){
  return mapId===c().mapId&&active()?{ok:true,config:{id:c().areaId,mapId:mapId,encounters:c().encounters}}:forMap.apply(this,arguments);
 };
 ArenaCampaignConfig.encounters=function(areaId){
  return areaId===c().areaId&&active()?{ok:true,config:c().encounters}:encounters.apply(this,arguments);
 };
 // Labelled markers for confirmed objects whose art does not exist yet.
 var update=Sprite_Character.prototype.update;
 Sprite_Character.prototype.update=function(){
  update.apply(this,arguments);
  if(this._dungeon39Checked||!(this._character instanceof Game_Event))return;
  this._dungeon39Checked=true;if(!active())return;
  var id=this._character.eventId(),mark=c().placeholders.filter(function(p){return p.eventId===id;})[0];if(!mark)return;
  var b=new Bitmap(72,40),s=new Sprite(b);b.fillRect(0,0,72,40,'#d8b45a');b.fillRect(2,2,68,36,'#1b1620');
  b.fontSize=15;b.drawText(mark.label,2,3,68,17,'center');b.fontSize=12;b.drawText('sem arte',2,20,68,15,'center');
  s.anchor.set(0.5,1);this.addChild(s);
 };
 // Ceiling objects stay above the player and turn translucent while the player stands under them.
 var updateOther=Sprite_Character.prototype.updateOther;
 Sprite_Character.prototype.updateOther=function(){
  updateOther.apply(this,arguments);
  if(!(this._character instanceof Game_Event)||!active())return;
  if(this._dungeon39Overhead===undefined){var id=this._character.eventId(),p=c().props.filter(function(v){return v.eventId===id&&v.overhead;})[0];this._dungeon39Overhead=p?p.overhead:null;}
  var o=this._dungeon39Overhead,t=o&&o.fadeTiles;
  if(t&&$gamePlayer.x===t[0]&&$gamePlayer.y>=t[1]&&$gamePlayer.y<=t[2])this.opacity=Math.min(this.opacity,o.opacity);
 };
 var createWindows=Scene_Map.prototype.createAllWindows;
 Scene_Map.prototype.createAllWindows=function(){
  createWindows.apply(this,arguments);if(!active())return;
  var w=this._dungeon39Info=new Window_Base(0,0,Graphics.boxWidth,60);
  w.contents.fontSize=18;w.drawText(c().title+' · piloto em RAM · Esc: menu, pontos e saída',0,-6,w.contentsWidth());this.addWindow(w);
 };
 var updateMap=Scene_Map.prototype.update;
 Scene_Map.prototype.update=function(){updateMap.apply(this,arguments);if(this._dungeon39Info)this._dungeon39Info.visible=!$gameMessage.isBusy();};
 var menu=Window_MenuCommand.prototype.addOriginalCommands;
 Window_MenuCommand.prototype.addOriginalCommands=function(){menu.apply(this,arguments);if(active())this.addCommand('Dungeon 39: pontos e RAM','arenaHammerfellDungeon39');};
 var create=Scene_Menu.prototype.createCommandWindow;
 Scene_Menu.prototype.createCommandWindow=function(){create.apply(this,arguments);this._commandWindow.setHandler('arenaHammerfellDungeon39',function(){SceneManager.goto(Points);});};
 function Commands(){this.initialize.apply(this,arguments);}
 Commands.prototype=Object.create(Window_Command.prototype);Commands.prototype.constructor=Commands;
 Commands.prototype.windowWidth=function(){return Graphics.boxWidth-48;};
 Commands.prototype.standardFontSize=function(){return 20;};
 Commands.prototype.itemHeight=function(){return 34;};
 Commands.prototype.makeCommandList=function(){
  c().points.forEach(function(p,i){this.addCommand(p.name,'point',true,i);},this);
  this.addCommand('Guardar teste em RAM','store');this.addCommand('Carregar teste da RAM','load');
  this.addCommand('Voltar à exploração','cancel');this.addCommand('Sair → título','leave');
 };
 function Points(){this.initialize.apply(this,arguments);}
 Points.prototype=Object.create(Scene_MenuBase.prototype);Points.prototype.constructor=Points;
 Points.prototype.create=function(){
  Scene_MenuBase.prototype.create.call(this);
  var w=this._commands=new Commands(24,24);
  function act(ok){if(ok){neutral();SceneManager.pop();}else{SoundManager.playBuzzer();w.activate();}}
  w.setHandler('point',function(){act(ArenaHammerfellDungeon39.point(w.currentExt()));});
  w.setHandler('store',function(){act(ArenaHammerfellDungeon39.store());});
  w.setHandler('load',function(){if(!ArenaHammerfellDungeon39.load()){SoundManager.playBuzzer();w.activate();}});
  w.setHandler('cancel',function(){neutral();SceneManager.pop();});
  w.setHandler('leave',ArenaHammerfellDungeon39.leave);
  this.addWindow(w);
 };
 ArenaDebugHub.register({symbol:'arenaHammerfellDungeon39',name:'Hammerfell · dungeon 39 opcional (RAM)',category:'campaign',description:'Piloto opcional: planta completa, 14 portas e amostra de 8 inimigos. Sem quest, tesouro ou descanso. Esc: pontos.',saving:'Somente RAM · slots bloqueados'},ArenaHammerfellDungeon39.start);
})();
