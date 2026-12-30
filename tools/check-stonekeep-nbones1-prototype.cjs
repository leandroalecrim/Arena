'use strict';
// Read-only static preflight. Does not execute source scripts, rebuild or test movement.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {GitReader,sha,projectStonekeep}=require('./verify-delivery.cjs');
const root=path.resolve(__dirname,'..'),c=JSON.parse(fs.readFileSync(path.join(root,'doc/prototipos/STONEKEEP_NBONES1_PROTO.json'),'utf8')),reader=new GitReader(root),base=reader.resolve(c.baseDevelop);
const json=p=>JSON.parse(reader.read(base,p)),m=json('data/Map015.json'),flags=json('data/Tilesets.json')[m.tilesetId].flags;
const inv=json('doc/evidencias/m02-stonekeep-cobertura/inventario.json').decor.filter(v=>v.resource==='NBONES1.IMG');
const at=(x,y,z)=>m.data[(z*m.height+y)*m.width+x];
function passable(x,y){return[1,2,4,8].every(bit=>{for(const z of [3,2,1,0]){const f=flags[at(x,y,z)];if(f&16)continue;return !(f&bit);}return false;});}
assert.equal(inv.length,16);assert.equal(sha(reader.read(base,'data/Map015.json')),c.sourceMapSha256);assert.equal(m.events.length,c.sourceEventSlots);
assert.equal(sha(reader.read(c.approvedCommit,c.approvedAsset)),c.approvedSha256);assert.equal(sha(fs.readFileSync(path.join(root,c.approvedAsset))),c.approvedSha256);
assert.deepEqual(c.image.cell,[96,96]);assert.deepEqual(c.image.canvasAnchor,[48,96]);assert.deepEqual(c.image.renderOffset,[24,0]);assert.deepEqual(c.image.alphaBBox,[8,62,88,94]);
assert.deepEqual(c.physical.blockedCells,[]);assert.equal(c.physical.priority,0);assert.equal(c.physical.through,true);assert.equal(c.contractApproved,false);
const results=inv.map(v=>{const[x,y]=projectStonekeep(v.original),cells=[[x,y],[x+1,y]],events=m.events.filter(e=>e&&cells.some(p=>p[0]===e.x&&p[1]===e.y)).map(e=>e.id);return{original:v.original,logical:[x,y],visualCells:cells,regions:cells.map(([a,b])=>at(a,b,5)),floorTiles:cells.map(([a,b])=>at(a,b,0)),staticPassability:cells.map(([a,b])=>passable(a,b)),eventsOnVisualCells:events,conflicts:cells.some(([a,b])=>at(a,b,5)!==4||!passable(a,b))||events.length>0};});
for(const [i,s]of c.cases.entries()){assert(results.some(v=>JSON.stringify(v.original)===JSON.stringify(s.original)));assert.deepEqual(s.logical,projectStonekeep(s.original));assert.deepEqual(s.eventIds,[c.sourceEventSlots+i]);assert.equal(s.visualEventId,s.eventIds[0]);assert.deepEqual(s.eventCells,[s.logical]);assert.deepEqual(s.blockedCells,[]);}
const result={status:results.some(v=>v.conflicts)?'conflicts':'static_pass',base,approved:c.approvedCommit,inventory:16,selectedCases:c.cases.length,notBrowserEvaluated:c.notBrowserEvaluated.length,results,limit:'Static floor/coordinates only; no movement, original physics or distribution approval'};
console.log(process.argv.includes('--json')?JSON.stringify(result,null,2):'NBONES1 static: '+result.status+'; 16 origins; '+c.cases.length+' RAM cases; '+results.filter(v=>v.conflicts).length+' candidate conflicts. No browser traversal claimed.');process.exitCode=result.status==='static_pass'?0:1;
