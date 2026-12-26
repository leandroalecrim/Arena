// Restricted Rihad material correction. Original resources are read only by the existing checker.
// --apply: preflight official generator, apply contract, rebuild twice and verify.
// --verify: validate final tree against the frozen pre-correction base.
// Optional --out <tmp/...json>. No manual edits to generated maps.
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const ROOT=path.resolve(__dirname,'..'),BASE='b572191e71e57e0df74bba76c82aad172699e1ad';
const CONTRACT='doc/mapas/RIHAD_MATERIAIS_M02.json',PLAN='doc/mapas/RIHAD_MATERIAIS_CORRECAO_V01.json';
const RULES={'DBS1D.IMG':['b',122],'DBS2D.IMG':['p',59],'DNB1D.IMG':['n',25],'DTEPD.IMG':['t',6],'TTEPD.IMG':['t',6]};
const read=f=>JSON.parse(fs.readFileSync(path.join(ROOT,f),'utf8')),git=(ref,f)=>JSON.parse(cp.execFileSync('git',['show',ref+':'+f],{cwd:ROOT,maxBuffer:60e6}));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),write=(f,v)=>fs.writeFileSync(path.join(ROOT,f),JSON.stringify(v,null,2)+'\n');
function planFromOriginal(){
 const src=require('./check-rihad-materiais-original.cjs'),route=read('doc/mapas/RIHAD_PERCURSO_M02.json'),cells=[],counts={};
 assert.equal(src.W,128);assert.equal(src.H,128);assert.equal(route.scale,3);assert.equal(route.margin,2);
 for(let y=0;y<src.H;y++)for(let x=0;x<src.W;x++){
  const c=src.cell(x,y),rule=c.tex&&RULES[c.tex.resource];if(!rule)continue;
  assert(c.letter==='a'||c.letter===rule[0],'Unapproved existing material');counts[c.tex.resource]=(counts[c.tex.resource]||0)+1;
  cells.push({mif:[x,y],column:src.W-1-x,row:y,mvCenter:[3+3*(src.W-1-x),3+3*y],resource:c.tex.resource,from:'a',to:rule[0]});
 }
 for(const [resource,[,count]]of Object.entries(RULES))assert.equal(counts[resource],count,resource);
 assert.equal(cells.length,218);return{baseDevelop:BASE,researchCommit:'c9714124df9c0822a7aca7a4df26fef8831987b0',sourceMap1Sha256:src.plano.map1Sha256,counts,cells};
}
function patchedContract(plan){
 const c=git(BASE,CONTRACT);assert.equal(c.map1Sha256,plan.sourceMap1Sha256);
 for(const e of plan.cells){assert.equal(c.rows[e.row][e.column],e.from);c.rows[e.row]=c.rows[e.row].slice(0,e.column)+e.to+c.rows[e.row].slice(e.column+1);}return c;
}
function combinations(map){return new Set(map.arenaArchitectureEntries.map(s=>[s.wallAtlas,s.upper,s.lower,s.cap,s.side,s.rect[0]%2,s.rect[1]%2,s.doorAtlas,s.module.tile].join('/'))).size;}
function verifyDelta(map=read('data/Map009.json'),ref=BASE){
 assert.equal(cp.execFileSync('git',['rev-parse',ref],{cwd:ROOT,encoding:'utf8'}).trim(),BASE,'Only the frozen pre-material base is valid');
 const before=git(BASE,'data/Map009.json'),plan=read(PLAN),spec=read('doc/arte/m02-tilesets/rihad.json'),sets=read('data/Tilesets.json'),oldSets=git(BASE,'data/Tilesets.json');
 assert.equal(plan.baseDevelop,BASE);assert.equal(plan.cells.length,218);assert.deepEqual(read(CONTRACT),patchedContract(plan));assert.deepEqual(sets,oldSets);
 assert.deepEqual(spec,git(BASE,'doc/arte/m02-tilesets/rihad.json'));
 const families=Object.keys(spec.walls),start=256+Object.keys(spec.floors).length*4,expected=before.data.slice(),n=before.width*before.height,unique=new Set(),counts={};
 for(const e of plan.cells){
  assert.deepEqual(e.mvCenter,[3+3*(127-e.mif[0]),3+3*e.mif[1]]);assert.equal(e.row,e.mif[1]);assert.equal(e.column,127-e.mif[0]);assert.equal(e.to,RULES[e.resource][0]);counts[e.resource]=(counts[e.resource]||0)+1;
  assert(!unique.has(e.mif.join()));unique.add(e.mif.join());const delta=9*(families.indexOf(e.to)-families.indexOf('a'));
  for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const i=(e.mvCenter[1]+dy)*before.width+e.mvCenter[0]+dx;assert(i>=0&&i<n);assert.equal(Math.floor((before.data[i]-start)/9),families.indexOf('a'));expected[i]+=delta;}
 }
 for(const [resource,[,count]]of Object.entries(RULES))assert.equal(counts[resource],count);
 assert.deepEqual(map.data,expected,'Unexpected tile/layer change');let tiles=0;for(let i=0;i<n;i++)if(expected[i]!==before.data[i]){tiles++;assert.equal(sets[map.tilesetId].flags[expected[i]],sets[map.tilesetId].flags[before.data[i]],'Passage flag changed');}
 assert.equal(tiles,1962);
 const scrub={...map,data:before.data},doorIds={};
 for(const key of ['arenaEntranceSections','arenaArchitectureEntries']){
  assert.equal(map[key].length,before[key].length);const ids=[];
  map[key].forEach((e,i)=>{const old=before[key][i],family=Math.floor((map.data[e.y*map.width+e.x]-start)/9),upper=start+family*9+3,lower=upper+3,allowed={...old,upper,lower,...('cap'in old?{cap:upper-3}:{})};
   assert.deepEqual(e,allowed,'Unexpected geometry/event reference change');if(e.upper!==old.upper)ids.push(e.id);});assert.equal(ids.length,211);doorIds[key]=ids;scrub[key]=before[key];
 }
 assert.deepEqual(doorIds.arenaEntranceSections,doorIds.arenaArchitectureEntries);assert.deepEqual(scrub,before,'Non-material map field changed');
 assert.equal(combinations(before),16);assert.equal(combinations(map),66);
 return{base:BASE,contractCells:218,layer0Tiles:tiles,layers1to5Unchanged:true,doorMaterialReferences:211,dimensionsEventsRegionsAndOtherMetadataUnchanged:true,tilesetsAndPassageFlagsUnchanged:true,combinationsBefore:16,combinationsAfter:66,counts};
}
// Historical tests retain all their original assertions. Only independently verified
// material fields are restored for old snapshot comparisons; the browser serves real data.
function historicalMap(map,ref){verifyDelta(map,ref);const old=git(BASE,'data/Map009.json');return{...map,data:old.data,arenaEntranceSections:old.arenaEntranceSections,arenaArchitectureEntries:old.arenaArchitectureEntries};}
function dataSnapshot(){return Object.fromEntries(fs.readdirSync(path.join(ROOT,'data')).filter(f=>f.endsWith('.json')).sort().map(f=>[f,hash(fs.readFileSync(path.join(ROOT,'data',f)).toString().replace(/\r\n/g,'\n'))]));}
function rebuild(){cp.execFileSync(process.execPath,['tools/build-rihad-arrival.cjs'],{cwd:ROOT,stdio:'pipe',maxBuffer:16e6});}
function apply(){
 const plan=planFromOriginal(),current=read(CONTRACT),original=git(BASE,CONTRACT),patched=patchedContract(plan);let preflight;
 if(JSON.stringify(current)===JSON.stringify(original)){
  const before=dataSnapshot();rebuild();assert.deepEqual(dataSnapshot(),before,'Generator differs before correction: stop and inspect');preflight={dataJsonFiles:Object.keys(before).length,unchanged:true};
  write(PLAN,plan);write(CONTRACT,patched);
 }else{assert.deepEqual(current,patched,'Unexpected partial/extra material changes');assert.deepEqual(read(PLAN),plan);preflight={alreadyApplied:true};}
 rebuild();const first=dataSnapshot();rebuild();assert.deepEqual(dataSnapshot(),first,'Non-deterministic generator');
 const baseFiles=Object.keys(first);for(const f of baseFiles)if(f!=='Map009.json')assert.deepEqual(read('data/'+f),git(BASE,'data/'+f),f+' changed outside scope');
 return{preflight,rebuilds:2,stable:true,delta:verifyDelta()};
}
module.exports={BASE,PLAN,verifyDelta,historicalMap,combinations};
if(require.main===module){const report=process.argv.includes('--apply')?apply():verifyDelta(),i=process.argv.indexOf('--out');if(i>=0){const out=path.resolve(process.argv[i+1]);assert(out.startsWith(path.join(ROOT,'tmp')+path.sep)||out.startsWith(path.join(ROOT,'doc','evidencias')+path.sep));assert.equal(path.extname(out),'.json');fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n');}console.log(JSON.stringify(report,null,2));}
