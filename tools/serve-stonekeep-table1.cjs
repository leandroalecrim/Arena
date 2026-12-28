// Separate loopback server for this evaluation only; no change to the canonical dev server.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const root=path.resolve(__dirname,'..');
function createServer(options={}){
 return http.createServer((req,res)=>{
  const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname).replace(/^\/+/, '')||'index.html';
  const file=path.resolve(root,name==='__table1/contract.json'?'doc/prototipos/STONEKEEP_TABLE1_PROTO.json':name);
  const allowed=name==='index.html'||name==='__table1/contract.json'||name.startsWith('data/')||name.startsWith('js/')||name.startsWith('img/')||name.startsWith('audio/')||name.startsWith('fonts/')||name==='tools/prototypes/stonekeep-table1.js'||name==='art/candidates/stonekeep-table1-v01/table1-ew.png'||name.startsWith('icon/');
  if(!allowed||!file.startsWith(root+path.sep)){res.writeHead(403).end();return;}
  fs.readFile(file,(err,body)=>{
   if(!err&&name==='index.html'){const c=fs.readFileSync(path.join(root,'doc/prototipos/STONEKEEP_TABLE1_PROTO.json'),'utf8');body=Buffer.from(body.toString().replace('</body>','<script>window.__Table1Contract='+JSON.stringify(JSON.parse(c))+'</script><script src="tools/prototypes/stonekeep-table1.js"></script></body>'));}
   if(!err&&options.debugDisabled&&name==='data/ArenaDebugHub.json'){const c=JSON.parse(body);c.enabled=false;body=Buffer.from(JSON.stringify(c));}
   const types={html:'text/html',js:'application/javascript',json:'application/json',png:'image/png',css:'text/css',ttf:'font/ttf',woff:'font/woff',ogg:'audio/ogg',m4a:'audio/mp4'};
   res.writeHead(err?404:200,{'Cache-Control':'no-store','Content-Type':types[path.extname(file).slice(1)]||'application/octet-stream'});res.end(err?'':body);
  });
 });
}
module.exports={createServer,root};
if(require.main===module){
 const port=Number(process.env.TABLE1_PORT||8781),s=createServer();
 s.on('error',e=>{console.error('Servidor TABLE1 não iniciado:',e.message);process.exitCode=1;});
 s.listen(port,'127.0.0.1',()=>console.log('Protótipo TABLE1 isolado: http://127.0.0.1:'+s.address().port+'/ · Testes/Debug → Campanha e mapas → TABLE1; encerrar Ctrl+C'));
}
