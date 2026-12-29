// Generalized from TABLE1 prototype fb5a632. No game file or canonical server edits.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const root=path.resolve(__dirname,'..'),contractFile='doc/prototipos/STONEKEEP_WARDROBE_PROTO.json';
function createServer(options={}){
 const c=JSON.parse(fs.readFileSync(path.join(root,contractFile),'utf8'));
 return http.createServer((req,res)=>{
  let name;try{name=decodeURIComponent(new URL(req.url,'http://localhost').pathname).replace(/^\/+/, '')||'index.html';}catch{res.writeHead(400).end();return;}
  if(name.includes('\\')||name.includes('\0')||name.split('/').includes('..')){res.writeHead(403).end();return;}
  const file=path.resolve(root,name==='__object/contract.json'?contractFile:name);
  const allowed=name==='index.html'||name==='__object/contract.json'||['data/','js/','img/','audio/','fonts/','icon/'].some(p=>name.startsWith(p))||name==='tools/prototypes/stonekeep-object.js'||name===c.approvedAsset;
  if(!allowed||!file.startsWith(root+path.sep)){res.writeHead(403).end();return;}
  fs.readFile(file,(err,body)=>{
   if(!err&&name==='index.html')body=Buffer.from(body.toString().replace('</body>','<script>window.__StonekeepObjectContract='+JSON.stringify(c)+'</script><script src="tools/prototypes/stonekeep-object.js"></script></body>'));
   if(!err&&options.debugDisabled&&name==='data/ArenaDebugHub.json'){const v=JSON.parse(body);v.enabled=false;body=Buffer.from(JSON.stringify(v));}
   const types={html:'text/html',js:'application/javascript',json:'application/json',png:'image/png',css:'text/css',ttf:'font/ttf',woff:'font/woff',ogg:'audio/ogg',m4a:'audio/mp4'};
   res.writeHead(err?404:200,{'Cache-Control':'no-store','Content-Type':types[path.extname(file).slice(1)]||'application/octet-stream'});res.end(err?'':body);
  });
 });
}
module.exports={createServer,root,contractFile};
if(require.main===module){const port=Number(process.env.OBJECT_PROTO_PORT||8783),s=createServer();s.on('error',e=>{console.error(e.message);process.exitCode=1;});s.listen(port,'127.0.0.1',()=>console.log('WARDROBE RAM: http://127.0.0.1:'+s.address().port+'/ · Testes/Debug → Campanha e mapas; Ctrl+C encerra esta instância.'));}
