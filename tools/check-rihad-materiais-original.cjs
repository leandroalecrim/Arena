// Consulta somente leitura: material de cada célula de Rihad no Arena original x matriz atual.
// Não altera mapa, contrato, gerador ou instalação. Grava apenas o JSON indicado em argv[2].
// Uso: node tools/check-rihad-materiais-original.cjs [saida.json]
// ARENA_ORIGINAL = pasta ARENA; ARENA_EXE_UNPACKED = ACD.EXE descompactado (tabelas urbanas).
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const R=path.resolve(__dirname,'..'),A=process.env.ARENA_ORIGINAL||'D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA';
const EXE=process.env.ARENA_EXE_UNPACKED||'D:/RPG Maker MV/Projects/Arena/tmp/warrior/exe-unpacked.bin';
const json=p=>JSON.parse(fs.readFileSync(path.join(R,p),'utf8')),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const bsa=fs.readFileSync(path.join(A,'GLOBAL.BSA')),index={};
{const n=bsa.readUInt16LE(0);let at=2;for(let i=0;i<n;i++){const q=bsa.length-18*(n-i);const size=bsa.readUInt32LE(q+14);index[bsa.toString('latin1',q,q+12).split('\0')[0]]=[at,size];at+=size;}}
// Arquivo avulso na instalação tem precedência sobre GLOBAL.BSA.
const read=n=>{const f=path.join(A,n);if(fs.existsSync(f))return fs.readFileSync(f);assert(index[n],n);return bsa.subarray(index[n][0],index[n][0]+index[n][1]);};
// LZHUF (tipo 08), mesma leitura de tools/extract-hammerfell-dungeon39.cjs.
const hi=[],lo=[];[[1,32,3],[3,16,4],[8,8,5],[12,4,6],[24,2,7],[16,1,8]].reduce((v,[n,r,b])=>{for(let i=0;i<n;i++,v++)for(let k=0;k<r;k++){hi.push(v);lo.push(b);}return v;},0);
function type08(src,length){
 const history=Buffer.alloc(4096,32),out=[],idx=[],tree=[],freq=Array(314).fill(1);let hp=0,pos=0,bit=8,cur=0;
 for(let i=0;i<626;i++)idx.push((i>>1)+314);idx.push(0);for(let i=0;i<314;i++)idx.push(i);
 for(let i=627;i<941;i++)tree.push(i);for(let i=0;i<313;i++)tree.push(i*2);for(let i=0;i<313;i++)freq.push(freq[i*2]+freq[i*2+1]);
 const get=n=>{let v=0;while(n--){if(bit===8){cur=src[pos++]||0;bit=0;}v=v<<1|(cur>>(7-bit++)&1);}return v;},put=v=>{out.push(v);history[hp++&4095]=v;};
 while(out.length<length){let node=tree[626];while(node<627)node=tree[node+get(1)];let fi=idx[node];
  do{const f=++freq[fi];let ni=fi+1;if(ni<627&&freq[ni]<f){while(ni<627&&freq[ni]<f)ni++;ni--;freq[fi]=freq[ni];freq[ni]=f;[tree[fi],tree[ni]]=[tree[ni],tree[fi]];for(const at of[ni,fi]){const v=tree[at];idx[v]=at;if(v<627)idx[v+1]=at;}fi=ni;}fi=idx[fi];}while(fi);
  const c=node-627;if(c<256){put(c);continue;}
  const t=get(8),low=(t<<(lo[t]-2))|get(lo[t]-2),cp=hp-(hi[t]<<6|low&63)-1;for(let i=0;i<c-253;i++)put(history[(cp+i)&4095]);}
 return Buffer.from(out.slice(0,length));
}
function mif(name){
 const b=read(name),w=b.readUInt16LE(27),h=b.readUInt16LE(29),at=b.indexOf('LEVL'),seg=b.subarray(at+6,at+6+b.readUInt16LE(at+4)),d={w,h};
 for(let o=0;o+6<=seg.length;){const tag=seg.toString('latin1',o,o+4),n=seg.readUInt16LE(o+4),p=seg.subarray(o+6,o+6+n);o+=6+n;
  if(tag==='MAP1'||tag==='MAP2'){const raw=type08(p.subarray(2),p.readUInt16LE(0));d[tag]=Array.from({length:w*h},(_,i)=>raw.readUInt16LE(i*2));}}
 return d;
}
// 1. Texturas de DCN.INF: índice sequencial em @FLOORS + @WALLS, *MENU marca a folha de porta.
const key=[234,123,78,189,25,201,56,153],inf=Buffer.from(read('DCN.INF').map((v,i)=>v^((key[i%8]+i)&255))).toString('latin1');
const tex=[];let menu=null;
for(const line of inf.split('@FLATS')[0].split(/\r?\n/)){let m=/^\*MENU (\d+)/.exec(line);if(m){menu=+m[1];continue;}
 m=/^\s*(\w+\.(?:IMG|SET))\s*(?:#(\d+))?/i.exec(line);if(m){for(let i=0;i<+(m[2]||1);i++)tex.push({resource:m[1].toUpperCase(),frame:i,menu:i?null:menu});menu=null;}}
// 2. Cidade composta: semente, modelo e quarteirões a partir da instalação.
const exe=fs.readFileSync(EXE),city=read('CITYDATA.65'),at=city.indexOf('Rihad\0'),province=Math.floor(at/1228),local=(at%1228-28)/25;
const px=city.readUInt16LE(at+20),py=city.readUInt16LE(at+22),gid=(province<<5)+local;assert(exe.subarray(0x401E2,0x4021C).includes(gid));
const variant=gid%3,start=[...exe.subarray(0x4028F+2*(19+variant),0x4028F+2*(20+variant))],reserved=exe.subarray(0x402C8,0x402E3).toString('latin1').split('\0')[5+variant];
let rng=px*65536+py;const draw=()=>(rng=Math.imul(rng,7143469)>>>0)>>>16,plan=Array(36).fill(null);for(const c of reserved)plan[c.charCodeAt()]=-1;
const place=t=>{let i=draw()%36;while(plan[i]!==null)i=draw()%36;plan[i]=t;},codes=['EQ','MG','NB','TP','TV','TS','BS'],counts=[13,11,10,12,15,11,20];
for(let t=0;t<6;t++)place(t);
for(let k=plan.filter(v=>v===null).length;k--;){const n=draw();place(n<=0x7333?6:n<=0xA666?4:n<=0xCCCC?0:n<=0xE666?3:2);}
const base='CITYW'+(variant+1)+'.MIF',M=mif(base),W=M.w,H=M.h,block=Array(W*H).fill(base);
plan.forEach((t,i)=>{if(t<0)return;const rot='ABCD'[draw()%4],name=codes[t]+'BD'+Math.max(draw()%counts[t],1)+rot+'.MIF',b=mif(name),dx=start[0]+20*(i%6),dy=start[1]+20*Math.floor(i/6);
 for(let y=0;y<b.h;y++)for(let x=0;x<b.w;x++){const o=(dy+y)*W+dx+x;M.MAP1[o]=b.MAP1[y*b.w+x];M.MAP2[o]=b.MAP2[y*b.w+x];block[o]=name;}});
const raw=Buffer.alloc(W*H*2);M.MAP1.forEach((v,i)=>raw.writeUInt16LE(v,i*2));
const plano=json('doc/mapas/RIHAD_MATERIAIS_M02.json'),sinais=json('doc/mapas/RIHAD_SINALIZACAO_M02.json'),spec=json('doc/arte/m02-tilesets/rihad.json');
assert.equal(sha(raw),plano.map1Sha256,'composição difere da planta registrada');
// 3. Leitura de cada célula.
const word=v=>'0x'+v.toString(16).toUpperCase().padStart(4,'0');
const cell=(x,y)=>{const v=x<0||y<0||x>=W||y>=H?0:M.MAP1[y*W+x],n=v>>12;let i=-1,kind='vazio';
 if(v&&n<8){i=(v>>8)-1;kind=(v>>8)===(v&255)?'sólido':'plataforma';}else if(n===8)kind='objeto';else if(n===9){i=(v&255)-1;kind='transparente';}else if(n===10){i=(v&63)-1;kind='borda';}else if(n===11){i=(v&63)-1;kind='porta';}else if(n===13){i=(v&255)-1;kind='diagonal';}
 return{v,kind,tex:kind==='plataforma'?null:tex[i]||null,letter:plano.rows[y]?.[W-1-x]};};
// Folha de porta -> parede declarada no mesmo grupo *MENU do INF; letra do contrato que representa essa parede.
const GROUP={'DEQD.IMG':'DMEQUIP.SET','DTAVD.IMG':'DMTAVERN.SET','DMUD.IMG':'DMMUGUIL.SET','DTEPD.IMG':'DMTEMPLE.SET','DBS1D.IMG':'DMBS1.SET','DBS2D.IMG':'DMBS2.SET','DBS3D.IMG':'DMBS3.SET','DNB1D.IMG':'DMNOBLE.SET'};
const PLACA={'TEQD.IMG':'DMEQUIP.SET','TTAVD.IMG':'DMTAVERN.SET','TMUD.IMG':'DMMUGUIL.SET','TTEPD.IMG':'DMTEMPLE.SET'};
const LETRA={'DMEQUIP.SET':'a','DMBS1.SET':'b','DMBS2.SET':'p','DMNOBLE.SET':'n','DMTEMPLE.SET':'t'};
const alvo=c=>c.tex&&LETRA[GROUP[c.tex.resource]||PLACA[c.tex.resource]]||null;
module.exports={M,W,H,tex,cell,block,word,GROUP,PLACA,LETRA,alvo,plano,sinais,spec,read,sha};
if(require.main!==module)return;
const inc=(o,k)=>o[k]=(o[k]||0)+1;
// 4. Letra atual x recurso original, em todas as 16.384 células.
const letras={},trocas={};let celulasTroca=0;
for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=cell(x,y);inc(letras[c.letter]??={},c.kind+(c.tex?' '+c.tex.resource:''));
 const l=alvo(c);if(l&&l!==c.letter){assert.equal(c.letter,'a');celulasTroca++;inc(trocas,c.tex.resource+' a->'+l);}}
// 5. Quanto da imagem de cada folha repete, pixel a pixel, a parede do próprio grupo e das demais.
const parede=n=>{const b=read(n);return Array.from({length:b.length/4096},(_,i)=>b.subarray(i*4096,i*4096+4096));};
const folhas={};for(const f of Object.keys(GROUP)){const b=read(f);assert.equal(b.length,4096);folhas[f]={};for(const p of Object.values(GROUP))folhas[f][p]=+Math.max(...parede(p).map(q=>{let n=0;for(let i=0;i<4096;i++)n+=q[i]===b[i];return n/40.96;})).toFixed(1);}
// 6. As 380 portas: original, vizinhas no original e família gravada hoje no Map009.
const mapa=json('data/Map009.json'),N=mapa.width*mapa.height,nomes=Object.keys(spec.walls),fam=t=>{const k=Math.floor((t-272)/9);return t>=272&&nomes[k]||null;};
const flags=json('data/Tilesets.json')[mapa.tilesetId].flags,entrada=new Map(mapa.arenaArchitectureEntries.map(e=>[e.x+','+e.y,e]));
const grupos={},portas=[],contagem=sim=>{const r={igual:0,misto:0,diferente:0},restantes=[];
 const familia=(x,y)=>{const f=fam(mapa.data[y*mapa.width+x]);if(!sim||!f)return f;const c=cell(W-1-Math.floor((x-2)/3),Math.floor((y-2)/3));return alvo(c)||f;};
 for(const e of mapa.arenaArchitectureEntries){const q=e.rect,p=familia(e.x,e.y),v=[];for(let y=q[1]-1;y<=q[3];y++)for(let x=q[0]-1;x<=q[2];x++){if(x>=q[0]&&x<q[2]&&y>=q[1]&&y<q[3]||mapa.data[5*N+y*mapa.width+x]!==1)continue;const f=familia(x,y);if(f)v.push([f,x,y]);}
  const k=v.every(f=>f[0]===p)?'igual':v.some(f=>f[0]===p)?'misto':'diferente';r[k]++;
  if(sim&&k!=='igual')restantes.push({porta:[e.x,e.y],familia:p,outras:[...new Set(v.filter(f=>f[0]!==p).map(([f,x,y])=>{const c=cell(W-1-Math.floor((x-2)/3),Math.floor((y-2)/3));return f+' = '+c.tex.resource;}))]});}
 return sim?{...r,restantes}:r;};
for(const d of sinais.doors){const c=cell(...d.original),f=cell(...d.facade),e=entrada.get(d.tile+''),lados=[[0,1],[0,-1],[1,0],[-1,0]].map(([a,b])=>cell(d.original[0]+a,d.original[1]+b)).filter(v=>v.kind==='sólido');
 assert.equal(c.kind,'sólido');const g=GROUP[c.tex.resource],viz=[...new Set(lados.map(v=>v.tex.resource))].sort();
 const atual=fam(e.upper),novo=alvo(f)||'a';
 portas.push({tipo:d.type,mv:d.tile,lado:{2:'sul',4:'oeste',6:'leste',8:'norte'}[d.side],mif:d.original,fachada:d.facade,bloco:block[d.original[1]*W+d.original[0]],map1:word(c.v),folha:c.tex.resource,paredeDoGrupo:g,vizinhasNoOriginal:viz,letraAtual:f.letter,familiaNoMapa:atual,letraCorreta:LETRA[g]||null,mudaria:novo!==atual});
 const q=grupos[c.tex.resource]??={parede:g,letraCorreta:LETRA[g]||'sem material no contrato',portas:0,comParedeDoGrupoVizinha:0,letraAtual:{}};q.portas++;q.comParedeDoGrupoVizinha+=viz.includes(g);inc(q.letraAtual,atual);}
// Passagem: a troca de família não pode mudar as flags nativas dos tiles de parede.
const flagsParede=[...new Set(['a','b','p','n','t'].flatMap(l=>Array.from({length:9},(_,i)=>flags[272+nomes.indexOf(l)*9+i])))];
const exemplos=[[336,64],[307,21],[323,21],[351,53],[313,42],[345,94]].map(p=>portas.find(d=>d.mv+''===p+'')).concat(['DBS3D.IMG','DNB1D.IMG','DMUD.IMG','DEQD.IMG'].map(f=>portas.find(d=>d.folha===f)));
const saida={titulo:'R5: material original x contrato atual de Rihad',cidade:{semente:'0x'+(px*65536+py).toString(16).toUpperCase().padStart(8,'0'),modelo:base,map1Sha256:sha(raw),confereComPlanta:true},
 fontes:{'GLOBAL.BSA':sha(bsa),'CITYDATA.65':sha(city),'DCN.INF':sha(read('DCN.INF')),'ACD.EXE descompactado':sha(exe),...Object.fromEntries([...new Set([...Object.keys(GROUP),...Object.values(GROUP)])].map(n=>[n,sha(read(n))]))},
 indiceDCN:tex.map((t,i)=>i+' '+t.resource+(t.menu===null?'':' *MENU '+t.menu)),letras,folhasPorPorta:grupos,percentualDePixelsIguaisNaMesmaPosicao:folhas,
 correcaoProposta:{celulas:celulasTroca,trocas,portasQueMudam:portas.filter(d=>d.mudaria).length,flagsDasFamiliasEnvolvidas:flagsParede,vizinhancaHoje:contagem(false),vizinhancaSimulada:contagem(true)},exemplos,portas};
const texto=JSON.stringify(saida,null,1).replace(/\n\s+(-?\d+)(,?)(?=\n)/g,' $1$2').replace(/(\d)\n\s+\]/g,'$1 ]')+'\n';
if(process.argv[2])fs.writeFileSync(process.argv[2],texto);
const {portas:_,exemplos:ex,indiceDCN,fontes,...resumo}=saida;console.log(JSON.stringify(resumo,null,1));ex.forEach(e=>console.log(JSON.stringify(e)));
