// Controlled in-memory mutations: historical normalization must never hide other edits.
const fs=require('fs'),assert=require('assert/strict'),{verifyDelta,historicalMap,BASE}=require('./rihad-material-correction.cjs');
const map=JSON.parse(fs.readFileSync('data/Map009.json')),copy=()=>JSON.parse(JSON.stringify(map)),cases=[];
for(const[name,change]of[
 ['unrelated layer0',m=>m.data[0]++],
 ['layer1 tile',m=>m.data[m.width*m.height]++],
 ['region',m=>m.data[5*m.width*m.height]++],
 ['event',m=>m.events[1].name+=' unexpected'],
 ['geometry',m=>m.arenaArchitectureEntries[0].rect[0]++],
 ['material reference',m=>m.arenaArchitectureEntries[0].upper++]]){
 const m=copy();change(m);assert.throws(()=>verifyDelta(m),undefined,name);assert.throws(()=>historicalMap(m,BASE),undefined,name+' normalization');cases.push(name);
}
assert.throws(()=>historicalMap(map,'HEAD'),undefined,'cannot normalize against current snapshot');verifyDelta(map);console.log(JSON.stringify({validDeltaAccepted:true,unauthorizedMutationsRejected:cases,arbitraryBaseRejected:true}));
