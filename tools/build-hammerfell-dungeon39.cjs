// Optional pilot: complete MIF composition of one Hammerfell world-map dungeon, RAM access only.
// Input is the versioned snapshot from extract-hammerfell-dungeon39.cjs; the original is not read here.
const fs=require('node:fs'),path=require('node:path'),R=path.resolve(__dirname,'..');
const read=f=>JSON.parse(fs.readFileSync(path.join(R,f),'utf8')),copy=v=>JSON.parse(JSON.stringify(v)),fail=m=>{throw Error('Dungeon 39: '+m);};
const MAP=26,TILESET=7,AREA='optional.hammerfell39',MAP_NAME='Hammerfell — dungeon 39 (piloto RAM)',MARGIN=2;
const REGION={solid:1,floor:4,water:5,door:6};
// Pilot-only tileset: a copy of tileset 7 plus the RFLOORC#2 panel overlay in slot E (tiles 768+8*row+col).
const PILOT_TILESET=18,PILOT_TILESET_NAME='Hammerfell — dungeon 39 (piloto RAM)',HATCH_IMAGE='Arena_Hammerfell39_RFloorC2_V01',HATCH=768;
const ENEMY={1:{enemyId:1,troopId:1,name:'Rato'},2:{enemyId:2,troopId:2,name:'Goblin'}};
// Encounter id = RD1.INF ITEM - 31: creatures 1-23, human classes 24-41.
const ORIGINAL_NAMES=['','Rat','Goblin','Lizard Man','Wolf','Snow Wolf','Orc','Skeleton','Minotaur','Spider','Ghoul','Hell Hound','Ghost','Zombie','Troll','Wraith','Homonculus','Ice Golem','Stone Golem','Iron Golem','Fire Daemon','Medusa','Vampire','Lich',...['Mage','Spellsword','Battlemage','Sorcerer','Healer','Nightblade','Bard','Burglar','Rogue','Acrobat','Thief','Assassin','Monk','Archer','Ranger','Barbarian','Warrior','Knight'].map(v=>v+' (humano)')];
function build(){
 const s=read('doc/mapas/HAMMERFELL_DUNGEON39_SOURCE.json'),[W,H]=s.size,grid=k=>s[k].map(r=>r.split(' ').map(v=>parseInt(v,16)));
 const M=grid('MAP1'),F=grid('FLOR').map(r=>r.map(v=>v>>8)),w=W*3+MARGIN*2,h=H*3+MARGIN*2,n=w*h;
 const view=([x,y])=>[W-1-x,y],center=p=>{const[u,y]=view(p);return[MARGIN+1+u*3,MARGIN+1+y*3];};
 const isStair=(x,y)=>x===s.stair.original[0]&&y===s.stair.original[1];
 const kind=(x,y)=>{
  if(x<0||y<0||x>=W||y>=H||isStair(x,y))return'solid';const v=M[y][x];
  if(v===0)return F[y][x]===13?'water':'floor';
  if(v>>12===8)return'flat';if(v>>12===11)return'door';
  if(!(v&0x8000)&&(v===0x7800||(v>>8&127)===(v&127)))return'solid';
  return fail('voxel não previsto 0x'+v.toString(16)+' em '+[x,y]);
 };
 const tilesets=read('data/Tilesets.json'),set=tilesets[TILESET];
 if(set.tilesetNames[5]!=='Arena_Dungeon_M14_R03'||set.tilesetNames[6]!=='Arena_Fang_Mine_V01_C')fail('tileset 7 mudou');
 const cellAt=(x,y)=>[W-1-Math.floor((x-MARGIN)/3),Math.floor((y-MARGIN)/3)];
 const solidAt=(x,y)=>x<MARGIN||y<MARGIN||x>=w-MARGIN||y>=h-MARGIN||kind(...cellAt(x,y))==='solid';
 // Cap 1 tile + two face rows only where the next cell to the south is open.
 const masonry=(x,y,openSouth)=>{const row=(y-MARGIN+3)%3;return openSouth&&row?(row===1?5:13)+x%2:4;};
 const data=Array(n*6).fill(0),put=(z,x,y,v)=>{data[z*n+y*w+x]=v;},region=(x,y)=>data[5*n+y*w+x];
 const floorTile=(x,y,family)=>family+(x&1)+2*(y&1),GRAVEL=256,PLACEHOLDER_FLOOR=264;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  if(solidAt(x,y)){put(0,x,y,masonry(x,y,y+3<h&&!solidAt(x,y+3)));put(5,x,y,REGION.solid);continue;}
  const[ox,oy]=cellAt(x,y),k=kind(ox,oy);
  put(0,x,y,k==='water'?2048:floorTile(x,y,GRAVEL));if(F[oy][ox]===8)put(1,x,y,HATCH+8*((y-MARGIN)%3)+(x-MARGIN)%3);
  put(5,x,y,k==='water'?REGION.water:k==='door'?REGION.door:REGION.floor);
 }
 const events=[null],pageBase=copy(read('data/Map013.json').events[600].pages[0]);
 const script=code=>[{code:355,indent:0,parameters:[code]},{code:0,indent:0,parameters:[]}];
 const image=(characterName='',direction=2,pattern=0,tileId=0)=>({tileId,characterName,characterIndex:0,direction,pattern});
 function add(name,note,[x,y],pages){if(events.some(e=>e&&e.x===x&&e.y===y))fail('evento sobreposto em '+[x,y]);const id=events.length;events.push({id,name,note,x,y,pages});return id;}
 const page=o=>Object.assign(copy(pageBase),o);

 // Entrance/exit: the only LEVELUP voxel of this single-level dungeon.
 const[sx,sy]=center(s.stair.original);
 if(region(sx,sy+2)!==REGION.floor)fail('escada sem acesso ao sul');
 add('Saída · escada','hammerfell39.exit',[sx,sy+1],[page({image:image('!$Arena_Hammerfell39_StairUp_V01'),list:script('ArenaHammerfellDungeon39.exit();')})]);
 for(const dx of[-1,1])add('Saída · área de interação','hammerfell39.exit',[sx+dx,sy+1],[page({image:image(),list:script('ArenaHammerfellDungeon39.exit();')})]);

 // Doors: nine native parts, fixed collider section, no locks in the source.
 const donorMap=read('data/Map015.json'),donor=read('data/ArenaStonekeepWhole.json').doors[0],template=donor.eventIds.map(id=>donorMap.events[id]),doors=[];
 for(let oy=0;oy<H;oy++)for(let ox=0;ox<W;ox++){
  if(kind(ox,oy)!=='door')continue;
  const open=(dx,dy)=>kind(ox+dx,oy+dy)!=='solid',ew=open(-1,0)&&open(1,0),ns=open(0,-1)&&open(0,1);
  if(ew===ns)fail('eixo de porta ambíguo em '+[ox,oy]);
  const raw=M[oy][ox],sliding=(raw&0xc0)===0x40,texture=raw&63;
  if(!sliding&&raw!==0xb014||sliding&&![0x3b,0x3c].includes(texture))fail('porta não prevista 0x'+raw.toString(16));
  const id='hammerfell39.door.mif'+ox+'.'+oy,[cx,cy]=center([ox,oy]),eventIds=[];
  for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){
   const part=copy(template[(dy+1)*3+dx+1]),x=cx+dx,y=cy+dy,collider=ew?dx===0:dy===0,visual=dx===0&&dy===1;
   part.pages.forEach((p,i)=>{
    p.through=i===1||!(sliding||collider);p.directionFix=true;p.list=script("ArenaHammerfellDungeon39.door('"+id+"');");
    p.image=sliding?image('',2,0,i===0?masonry(x,y,ns):0):image(visual?'!$Arena_Mine_SteelDoor_V01':'',ew?6:2);
   });
   eventIds.push(add(id+' / '+(dx+1)+','+(dy+1),sliding?'porta corrediça com textura de parede':'porta metálica',[x,y],part.pages));
  }
  doors.push({id,sourceOriginal:[ox,oy],view:view([ox,oy]),raw:'0x'+raw.toString(16),motion:sliding?'sliding':'swinging',texture:sliding?'DWR01.SET#'+(texture-0x3b):'DOOR5.IMG',axis:ew?'east-west':'north-south',lockValue:null,center:[cx,cy],eventIds,visualEventId:eventIds[7],footprint:[cx-1,cy-1,3,3]});
 }

 // Static flats. Missing art gets a labelled marker in this technical area only.
 // One registry for all flat assets; ROOTS1/2 share the session-only opacity hook.
 const FLATS={
  0x8001:{resource:'BRAZIER.DFA',file:'!$Arena_Fang_brazier_V02',solid:true,name:'Braseiro'},
  0x8006:{resource:'NCOLUMN1.IMG',file:'!$Arena_Hammerfell39_Column_V01',solid:true,name:'Coluna'},
  0x8010:{resource:'ROOTS1.IMG',file:'!$Arena_Hammerfell39_Roots1_V01',solid:false,name:'Raízes no teto',overhead:{rows:2,opacity:150}},
  0x8011:{resource:'ROOTS2.IMG',file:'!$Arena_Hammerfell39_Roots2_V01',solid:false,name:'Raízes no teto',overhead:{rows:2,opacity:150}}
 };
 const props=[],placeholders=[];
 for(let oy=0;oy<H;oy++)for(let ox=0;ox<W;ox++){
  if(kind(ox,oy)!=='flat')continue;const f=FLATS[M[oy][ox]];if(!f)fail('objeto não previsto em '+[ox,oy]);
  const at=center([ox,oy]),id='hammerfell39.prop.mif'+ox+'.'+oy,eventId=add(f.name,id,at,[page({image:image(f.file),through:!f.solid,priorityType:f.solid?1:2})]);
  props.push({id,eventId,original:[ox,oy],origin:at,resource:f.resource,collision:f.solid?'solid':'passable',asset:f.file||null,...(f.overhead?{overhead:{fadeTiles:[at[0],at[1]-f.overhead.rows,at[1]],opacity:f.overhead.opacity}}:{})});
  if(f.label)placeholders.push({eventId,label:f.label});
 }
 const floorPlaceholders=[],coveredWater=[];
 for(let oy=0;oy<H;oy++)for(let ox=0;ox<W;ox++){const k=kind(ox,oy);if(k!=='solid'&&F[oy][ox]===8)floorPlaceholders.push([ox,oy]);if(k==='solid'&&F[oy][ox]===13)coveredWater.push([ox,oy]);}

 const sample=rollSample(s,(x,y)=>x>=0&&y>=0&&x<W&&y<H&&!isStair(x,y)&&M[y][x]===0&&F[y][x]<12),visuals=read('data/ArenaStonekeepWhole.json').encounters.mapVisuals,entries=[],mapVisuals={};
 for(const roll of sample.rolls){
  const known=ENEMY[roll.original.id];roll.status=known?'implementado':'pendente de asset';
  roll.spawns.forEach((original,i)=>{
   if(!known)return;const id='hammerfell39.sample.'+roll.index+'.'+(i+1),origin=center(original),visual=visuals[known.enemyId];
   const eventId=add(known.name+' / '+id,'ArenaEncounter:'+id,origin,[page({image:image(visual.file,2,1),trigger:2,through:false,walkAnime:true,directionFix:false,moveSpeed:3,list:script("ArenaEncounters.start('"+id+"');")})]);
   mapVisuals[known.enemyId]=copy(visual);entries.push({id,eventId,enemyId:known.enemyId,troopId:known.troopId,origin,radius:2,regions:[REGION.floor],interval:90,scale:1,questSpecific:false,sourceOriginal:original,sampleRoll:roll.index});
  });
 }
 const entry={id:'hammerfell39.arrival',mapId:MAP,x:sx,y:sy+3,direction:2},at=(name,u,y)=>({name,position:[MARGIN+1+u*3,MARGIN+1+y*3]});
 const points=[{name:'Entrada / escada',position:[entry.x,entry.y]},at('Salão da água, norte',28,3),at('Canal oeste',5,5),at('Porta metálica central',37,10),at('Passagem corrediça, sul',19,23),at('Coluna, sudoeste',10,29),at('Ala nordeste',54,2),at('Extremo sudeste',61,30)];
 for(const p of points){const[x,y]=p.position;if(![REGION.floor,REGION.water].includes(region(x,y))||events.some(e=>e&&e.x===x&&e.y===y))fail('ponto técnico bloqueado '+p.name);}

 // Every open tile must connect to the arrival once doors open; nothing was carved or sealed for this.
 const blocked=new Set(events.filter(e=>e&&!doors.some(d=>d.eventIds.includes(e.id))&&!e.pages[0].through&&e.pages[0].trigger===0).map(e=>e.y*w+e.x)),seen=new Set([entry.y*w+entry.x]),queue=[...seen];
 for(let i=0;i<queue.length;i++)for(const d of[1,-1,w,-w]){const q=queue[i]+d;if(!seen.has(q)&&data[5*n+q]!==REGION.solid&&!blocked.has(q)){seen.add(q);queue.push(q);}}
 const openTiles=data.slice(5*n).filter(v=>v!==REGION.solid).length;if(seen.size+blocked.size!==openTiles)fail('áreas desconectadas: '+(openTiles-blocked.size-seen.size)+' tiles');

 const map={...copy(donorMap),width:w,height:h,data,events,tilesetId:PILOT_TILESET,displayName:'',note:'Piloto opcional; somente sessão RAM. Gerado por tools/build-hammerfell-dungeon39.cjs.'};
 const config={schemaVersion:1,mapId:MAP,tilesetId:PILOT_TILESET,areaId:AREA,title:'Hammerfell · dungeon 39',entry,points,source:{snapshot:'doc/mapas/HAMMERFELL_DUNGEON39_SOURCE.json',seed:s.seed,blocks:s.level.blockNames},
  coordinates:{original:'MIF base zero',formula:'x=3+3*(63-originalX), y=3+3*originalY'},doors,doorAnimationFrames:24,swimming:{enabled:true,regionId:REGION.water,autotileKind:0,depth:32,offsetY:8},props,placeholders,
  encounters:{schemaVersion:1,mapId:MAP,areaId:AREA,completionQuestId:'optional.hammerfell39.none',mapVisuals,entries},sample,treasures:[],restPoints:[],
  pending:{floorHatch:{resource:'RFLOORC.SET#2',cells:floorPlaceholders,asset:HATCH_IMAGE,status:'amostra visual; nenhuma função original declarada ou implementada'},coveredWater:{note:'Parede MAP1 sobre FLOR aquático; passagem não comprovada, mantida sólida.',cells:coveredWater}},
  coverage:{openCells:M.flatMap((r,y)=>r.map((_,x)=>kind(x,y))).filter(k=>k!=='solid').length,openTiles,doors:doors.length,props:props.length,encounters:entries.length,sampleRolls:sample.rolls.length}};
 const infos=read('data/MapInfos.json');if(infos[MAP]&&infos[MAP].name!==MAP_NAME)fail('Map026 ocupado');
 while(infos.length<MAP)infos.push(null);
 infos[MAP]={id:MAP,name:MAP_NAME,expanded:true,order:MAP,parentId:0,scrollX:0,scrollY:0};
 const write=(f,text)=>fs.writeFileSync(path.join(R,f),text+'\n');
 // One appended Tilesets.json line, written textually: the other records keep their bytes.
 const tsText=fs.readFileSync(path.join(R,'data/Tilesets.json'),'utf8'),eol=tsText.includes('\r\n')?'\r\n':'\n',lines=tsText.replace(/\r?\n$/,'').split(/\r?\n/);
 if(tilesets[PILOT_TILESET]&&tilesets[PILOT_TILESET].name!==PILOT_TILESET_NAME)fail('tileset '+PILOT_TILESET+' ocupado');
 const own={...copy(set),id:PILOT_TILESET,name:PILOT_TILESET_NAME,note:'Cópia do tileset 7 só para o Map026; E: sobreposição RFLOORC#2. Gerado por tools/build-hammerfell-dungeon39.cjs.'};
 if(own.tilesetNames[8])fail('slot E do tileset 7 ocupado');own.tilesetNames[8]=HATCH_IMAGE;for(let r=0;r<3;r++)for(let c=0;c<3;c++)own.flags[HATCH+8*r+c]=0;
 const ownLine=JSON.stringify(own);if(tilesets[PILOT_TILESET])lines[PILOT_TILESET+1]=ownLine+(lines[PILOT_TILESET+1].endsWith(',')?',':'');else{if(tilesets.length!==PILOT_TILESET)fail('Tilesets.json não termina em '+(PILOT_TILESET-1));lines[lines.length-2]+=',';lines.splice(lines.length-1,0,ownLine);}
 if(lines[PILOT_TILESET+1].replace(/,$/,'')!==ownLine)fail('linha do tileset fora de lugar');fs.writeFileSync(path.join(R,'data/Tilesets.json'),lines.join(eol)+eol);
 write('data/Map026.json',JSON.stringify(map));write('data/ArenaHammerfellDungeon39.json',JSON.stringify(config,null,1));write('data/MapInfos.json','[\n'+infos.map(v=>JSON.stringify(v)).join(',\n')+'\n]');
 console.log('Map026 '+w+'×'+h+': '+JSON.stringify(config.coverage));return config;
}
// Finite sample of the original's random process: one encounter per quest-target
// point (TARG) of the two blocks, as if the player stood there. Not a canonical layout.
function rollSample(s,valid){
 const e=s.encounters,playerLevel=0;let value=Number(s.seed);
 const next=max=>{value=Math.imul(value,7143469)>>>0;const v=value>>>16;return max?v%max:v;};
 const dice=max=>{if(max<=8)return next(max);let total=max,sides;while(!(sides=[6,5].find(d=>total%d===0)))total++;let sum=0;for(let i=0;i<total/sides;i++)sum+=next(sides+1);return sum>max?dice(max):sum;};
 const used=new Set(),rolls=s.targets.map((target,i)=>{
  let level=Math.min(playerLevel+1,20)+next(4);
  for(;;){let r=dice(level*2);if(r>level)r=level*2-r;if(r>=level>>1){level=Math.max(r,1);break;}level=(level>>1)*2;}
  if(playerLevel===0&&level>=2)level=next(3);
  const matches=[];e.indices.forEach((v,k)=>{if(v===level&&matches.length<2)matches.push(k);});
  const row=matches[next()&1],[count,id,tableLevel]=e.table[row],spawns=[];
  for(let c=0;c<count;c++){
   let found=null;
   for(let shift=6;!found;shift>>=1){if(!shift)fail('amostra sem posição');for(let a=0;a<40&&!found;a++){
    const delta=()=>(next()<<16>>16)>>shift,x=(target[0]*128+64+delta())>>7,y=(target[1]*128+64+delta())>>7;
    if(x===target[0]&&y===target[1]||used.has(x+','+y)||!valid(x,y))continue;found=[x,y];}}
   used.add(found.join());spawns.push(found);
  }
  return{index:i+1,reference:target,encounterLevel:level,tableRow:row,original:{count,id,level:tableLevel,name:ORIGINAL_NAMES[id]||fail('criatura '+id+' sem nome')},spawns};
 });
 return{canonical:false,method:'PRNG e tabela 7 do original; semente da dungeon; um sorteio por ponto TARG; nível 1 do personagem técnico',seed:s.seed,playerLevelZeroBased:playerLevel,originalChancePercent:{exploring:e.chances[3],resting:e.chances[8]},rolls};
}
module.exports=build;if(require.main===module)build();
