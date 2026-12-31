#!/usr/bin/env node
'use strict';
// Read committed export manifests as data. Never infer documentary approval.
const {execFileSync}=require('node:child_process');
const {createHash}=require('node:crypto');
const path=require('node:path');
function main(args){
  let root='.', ref='HEAD', manifest, json=false;
  for(let i=0;i<args.length;i++){
    const a=args[i];
    if(a==='--json') json=true;
    else if(['--root','--ref','--manifest'].includes(a)){
      const v=args[++i]; if(!v) throw Error('Missing argument');
      if(a==='--root') root=v; else if(a==='--ref') ref=v; else manifest=v;
    } else throw Error('Unknown argument: '+a);
  }
  function safe(p){
    if(typeof p!=='string'||!p||path.posix.isAbsolute(p)||p.includes('\\')||p.includes(':')||p.split('/').some(x=>!x||x==='..'||x==='.'||x==='.git')) throw Error('Invalid repository path');
    return p;
  }
  const git=a=>execFileSync('git',['-C',root,...a],{maxBuffer:64*1024*1024,stdio:['ignore','pipe','pipe']});
  const commit=git(['rev-parse','--verify','--end-of-options',ref+'^{commit}']).toString().trim();
  const read=p=>git(['show',commit+':'+safe(p)]);
  const m=JSON.parse(read(safe(manifest)));
  const checks=[];
  for(const [section,s] of Object.entries(m)){
    if(!s||typeof s!=='object'||!s.output) continue;
    for(const [role,p,h] of [['source',s.source,s.sourceSha256],['output',s.output,s.outputSha256]]){
      if(!/^[a-f0-9]{64}$/i.test(h||'')) throw Error('Missing SHA-256: '+section+'.'+role);
      const b=read(p), actual=createHash('sha256').update(b).digest('hex');
      const png=b.length>=24&&b.subarray(0,8).equals(Buffer.from([137,80,78,71,13,10,26,10]));
      checks.push({section,role,path:p,sha256:actual,expectedSha256:h,pass:actual===h,pngSize:png?[b.readUInt32BE(16),b.readUInt32BE(20)]:null});
    }
  }
  if(!checks.length) throw Error('No supported export sections (source/output/hash)');
  const result={schemaVersion:1,commit,manifest,technicalStatus:checks.every(c=>c.pass)?'pass':'failed',documentaryApproval:'unknown',checks,limitations:['Only committed manifest links, SHA-256 and PNG header dimensions; no alpha, visual quality, movement or gameplay evaluation.','Approval is not inferred from file availability, folder name or prose; consult the cited decision documents manually.']};
  console.log(json?JSON.stringify(result,null,2):`${result.technicalStatus}: ${checks.length} files; ${commit}; documentaryApproval=unknown`);
  process.exitCode=result.technicalStatus==='pass'?0:1;
}
try{main(process.argv.slice(2));}catch(e){console.error('invalid_input: '+e.message);process.exitCode=2;}
