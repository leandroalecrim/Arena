'use strict';
// Explicit loopback-only technical server, based on SKEL03 prototype b04f788.
// Fixed Git runtime avoids a second full checkout. No writes, publish or automatic approval.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {GitReader,sha}=require('./verify-delivery.cjs');
const root=path.resolve(__dirname,'..'),contractFile='doc/prototipos/STONEKEEP_NBONES1_PROTO.json';
function createServer(options={}){
 const c=JSON.parse(fs.readFileSync(path.join(root,contractFile),'utf8')),reader=new GitReader(root),commit=reader.resolve(c.baseDevelop);
 const asset=reader.read(reader.resolve(c.approvedCommit),c.approvedAsset);
 if(sha(asset)!==c.approvedSha256||!asset.equals(fs.readFileSync(path.join(root,c.approvedAsset))))throw Error('Approved PNG changed');
 return http.createServer((req,res)=>{
  if(req.method!=='GET'){res.writeHead(405).end();return;}
  let name;try{name=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname).replace(/^\/+/, '')||'index.html';}catch{res.writeHead(400).end();return;}
  if(name.includes('\\')||name.includes('\0')||name.split('/').some(p=>p==='..'||p==='.')){res.writeHead(403).end();return;}
  const adapter='tools/prototypes/stonekeep-nbones1-object.js';
  const allowed=name==='index.html'||name==='__object/contract.json'||name===adapter||name===c.approvedAsset||['data/','js/','img/','audio/','fonts/','icon/'].some(p=>name.startsWith(p));
  if(!allowed){res.writeHead(403).end();return;}
  try{
   let body=name==='__object/contract.json'?Buffer.from(JSON.stringify(c)):name===adapter?fs.readFileSync(path.join(root,adapter)):name===c.approvedAsset?asset:reader.read(commit,name);
   if(name==='index.html')body=Buffer.from(body.toString().replace('</body>','<script>window.__StonekeepObjectContract='+JSON.stringify(c)+'</script><script src="'+adapter+'"></script></body>'));
   if(options.debugDisabled&&name==='data/ArenaDebugHub.json'){const d=JSON.parse(body);d.enabled=false;body=Buffer.from(JSON.stringify(d));}
   const types={html:'text/html',js:'application/javascript',json:'application/json',png:'image/png',css:'text/css',ttf:'font/ttf',woff:'font/woff',ogg:'audio/ogg',m4a:'audio/mp4'};
   res.writeHead(200,{'Cache-Control':'no-store','Content-Type':types[path.extname(name).slice(1)]||'application/octet-stream'});res.end(body);
  }catch{res.writeHead(404,{'Cache-Control':'no-store'}).end();}
 });
}
module.exports={createServer,root,contractFile};
if(require.main===module){const port=Number(process.env.OBJECT_PROTO_PORT||8787),server=createServer();server.on('error',e=>{console.error(e.message);process.exitCode=1;});server.listen(port,'127.0.0.1',()=>console.log('NBONES1 técnico RAM: http://127.0.0.1:'+server.address().port+'/ · Testes/Debug → Campanha e mapas; Ctrl+C encerra esta instância. Use perfil descartável.'));}
