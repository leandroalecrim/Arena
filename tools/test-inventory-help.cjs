// Ajuda do inventário: nome separado da descrição, quebras, continuação e modais preservados.
// Uso: node tools/test-inventory-help.cjs [--base <commit>]
// --base serve o Arena_Inventory.js desse commit para as capturas "antes" e compara os modais pixel a pixel.
// [ARENA_PLAYWRIGHT=...] [ARENA_EVIDENCE_DIR=...]. Servidor próprio em porta livre.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict'),{execFileSync}=require('node:child_process'),{chromium}=require(process.env.ARENA_PLAYWRIGHT||'playwright');
const root=path.resolve(__dirname,'..'),out=process.env.ARENA_EVIDENCE_DIR||path.join(root,'doc/evidencias/qualidade-ajuda-inventario'),PLUGIN='js/plugins/Arena_Inventory.js';
const arg=process.argv.indexOf('--base'),base=arg>0?process.argv[arg+1]:null;
const types={'.html':'text/html; charset=utf-8','.js':'application/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.css':'text/css; charset=utf-8','.png':'image/png','.ttf':'font/ttf','.ogg':'audio/ogg','.m4a':'audio/mp4'};
const server=http.createServer((req,res)=>{const rel=decodeURIComponent(new URL(req.url,'http://x').pathname).slice(1)||'index.html',file=path.resolve(root,rel);if(!file.startsWith(root+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404);res.end();return;}res.writeHead(200,{'Content-Type':types[path.extname(file)]||'application/octet-stream','Cache-Control':'no-store'});fs.createReadStream(file).pipe(res);});
const LONG='Texto controlado de teste: '+Array.from({length:60},(_,n)=>'palavra'+(n+1)).join(' ')+' fim.';
// Casos só em memória: os itens do banco não mudam.
const CASES=[
    ['pocao-curta',2],
    ['nome-longo',2,{name:'Poção de cura destilada pelos alquimistas da guarda de honra da Prisão Imperial para as expedições mais longas às masmorras de Hammerfell'}],
    ['quebra-explicita',5],
    ['quebras-vazias',2,{description:'Primeira linha.\n\nTerceira linha.'}],
    ['texto-real-mais-longo',11],
    ['texto-excedente',2,{description:LONG}],
    ['palavra-sem-espacos',2,{description:'x'.repeat(230)}]
];
async function open(browser,url,viewport,source){
    const context=await browser.newContext({viewport,deviceScaleFactor:2}),p=await context.newPage(),errors=[];
    p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400)errors.push(r.url());});
    if(source)await p.route('**/'+PLUGIN,r=>r.fulfill({contentType:types['.js'],body:source}));
    await p.goto(url);await p.waitForFunction(()=>window.ArenaInventory&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive()&&!SceneManager.isSceneChanging());
    await p.evaluate(()=>{ArenaBattle.startLab();$gameTemp._arenaInventoryLab=true;});
    await p.waitForFunction(()=>SceneManager._scene instanceof Scene_ArenaInventory&&SceneManager._scene.isActive());await p.waitForTimeout(500);
    await p.evaluate(()=>{$gameParty.gainItem($dataItems[11],1);SceneManager._scene.setMode('inventory');});
    const t={p,context,errors,
        key:async k=>{await p.keyboard.press(k,{delay:90});await p.waitForTimeout(150);},
        save:()=>p.evaluate(()=>JSON.stringify(DataManager.makeSaveContents())),
        text:()=>p.evaluate(()=>SceneManager._scene._helpWindow._text),
        pick:(id,patch)=>p.evaluate(([id,patch])=>{const s=SceneManager._scene,item=$dataItems[id];window.__original=window.__original||{};const o=window.__original[id]||(window.__original[id]={name:item.name,description:item.description});Object.assign(item,o,patch||{});const n=s._entries.indexOf(item);if(n<0)throw Error('missing item '+id);s._page=Math.floor(n/$arenaInventory.pageSize);s.refreshEntries();s.focus(s._itemWindow);s._itemWindow.select(n%$arenaInventory.pageSize);s._itemWindow.updateHelp();},[id,patch]),
        restore:()=>p.evaluate(()=>{Object.keys(window.__original).forEach(id=>Object.assign($dataItems[id],window.__original[id]));SceneManager._scene.refreshEntries();}),
        // Textos realmente desenhados na ajuda, com limites internos do quadro.
        rows:()=>p.evaluate(()=>{const w=SceneManager._scene._helpWindow,b=w.contents,draw=b.drawText,rows=[];b.drawText=function(text,x,y,max,line,align){const width=this.measureTextWidth(String(text)),left=align==='right'?x+max-width:align==='center'?x+(max-width)/2:x,baseline=y+line-(line-this.fontSize*.7)/2;rows.push({text:String(text),color:this.textColor,left,right:left+width,y,fits:width<=max+1&&left>=0&&left+width<=this.width+1&&baseline+this.fontSize*.25<=this.height,top:baseline-this.fontSize*.75,bottom:baseline+this.fontSize*.25});return draw.apply(this,arguments);};try{w.refresh();}finally{delete b.drawText;}return rows;}),
        // Tela inteira nos casos principais; nos demais, só ajuda e navegação.
        shot:async name=>{await p.waitForTimeout(200);const clip=/pocao-curta|texto-real|slot|equipamento/.test(name)?undefined:await p.evaluate(()=>{const c=Graphics._canvas.getBoundingClientRect();return{x:c.x,y:c.y,width:c.width,height:140*c.height/Graphics.height};});await p.screenshot({path:path.join(out,name+'.png'),clip});},
        // Conteúdo dos modais, sem o fundo da cena.
        modal:()=>p.evaluate(()=>{const s=SceneManager._scene;return[s._detail,s._confirm].map(w=>[w.visible,w.x,w.y,w.width,w.height,w.contents.canvas.toDataURL()]);})
    };return t;
}
const clean=rows=>{rows.forEach(r=>assert(r.fits,'fora do quadro: '+JSON.stringify(r)));rows.forEach((a,i)=>rows.slice(i+1).forEach(b=>assert(!(a.left<b.right&&a.right>b.left&&a.top<b.bottom-1&&a.bottom>b.top+1),'sobreposição: '+a.text+' / '+b.text)));};
const squash=s=>s.replace(/\s+/g,'');
async function modals(t){
    const result={};await t.p.evaluate(()=>SceneManager._scene.offer(3,{kind:'armor',id:1}));await t.p.waitForTimeout(250);result.comparacao=await t.modal();await t.key('Escape');
    await t.pick(5);await t.p.waitForTimeout(100);await t.key('Enter');result.livro=await t.modal();assert.equal(result.livro[1][0],true);await t.key('Escape');
    assert.equal(await t.p.evaluate(()=>SceneManager._scene._confirm.visible),false);return result;
}
async function run(browser,url,[label,viewport],baseSource){
    const checks=[],ok=c=>checks.push(label+': '+c),report={};let old;
    if(baseSource){const t=await open(browser,url,viewport,baseSource);for(const [name,id,patch] of CASES){await t.pick(id,patch);report[name]={antes:(await t.rows()).map(r=>r.text)};await t.shot('antes-'+name+'-'+label);}await t.restore();old=await modals(t);await t.context.close();}
    const t=await open(browser,url,viewport),{p}=t;report.escala=await p.evaluate(()=>{const c=Graphics._canvas.getBoundingClientRect();return{interno:[Graphics.width,Graphics.height],exibido:[c.width,c.height],escala:c.width/Graphics.width};});
    const before=await t.save();
    for(const [name,id,patch] of CASES){
        await t.pick(id,patch);const item=await p.evaluate(id=>({name:$dataItems[id].name,description:$dataItems[id].description,index:SceneManager._scene._itemWindow.index()}),id);
        const pages=[],seenLines=[];let seen='';for(;;){
            const rows=await t.rows();clean(rows);await t.shot('depois-'+name+(pages.length?'-p'+(pages.length+1):'')+'-'+label);
            const mark=rows.find(r=>/^\d+\/\d+$/.test(r.text)),body=rows.filter(r=>r.left<1);pages.push(rows.map(r=>r.text));seen+=body.map(r=>r.text).join(' ')+' ';seenLines.push(...body.map(r=>r.text));
            if(pages.length===1){assert.notEqual(body[0].color,body[body.length-1].color,'nome e descrição com a mesma cor');assert(!body.some(r=>r.text.includes(item.name.split(' ').pop()+' '+item.description.split(/\s/)[0])),'nome e descrição na mesma linha');}
            if(!mark)break;const [n,total]=mark.text.split('/').map(Number);assert.equal(n,pages.length);if(n===total)break;await t.key('Shift');
        }
        assert.equal(squash(seen),squash(item.name+item.description),'conteúdo incompleto em '+name);
        assert.equal(await p.evaluate(()=>SceneManager._scene._itemWindow.index()),item.index);
        if(name==='pocao-curta'){assert.deepEqual(pages,[[item.name,item.description]]);}
        if(name==='quebras-vazias')assert.deepEqual(seenLines,[item.name,'Primeira linha.','','Terceira linha.']);
        if(name==='quebra-explicita')assert.deepEqual(pages[0],[item.name].concat(item.description.split('\n')));
        if(name==='texto-excedente'){assert(pages.length>1);await t.key('Shift');assert((await t.rows()).some(r=>r.text==='1/'+pages.length));
            const c=await p.evaluate(()=>{const c=Graphics._canvas.getBoundingClientRect();return{x:c.x+c.width/2,y:c.y+40*c.height/Graphics.height};});await p.mouse.click(c.x,c.y,{delay:80});await p.waitForTimeout(150);assert((await t.rows()).some(r=>r.text==='2/'+pages.length));
            // Trocar a seleção volta ao início; o modal não deixa a ajuda reagir atrás dele.
            await t.pick(5);await t.pick(2,patch);assert((await t.rows()).some(r=>r.text==='1/'+pages.length));
            await p.evaluate(()=>SceneManager._scene.offer(3,{kind:'armor',id:1}));await t.key('Shift');assert((await t.rows()).some(r=>r.text==='1/'+pages.length));
            await p.mouse.click(c.x,c.y,{delay:80});await p.waitForTimeout(150);assert((await t.rows()).some(r=>r.text==='1/'+pages.length));assert.equal(await p.evaluate(()=>SceneManager._scene._confirm.visible),true);await t.key('Escape');}
        report[name]={...report[name],depois:pages};
    }
    ok('casos de texto íntegros, inclusive linha vazia, nome separado, dentro do quadro e sem sobreposição; Shift/clique paginam, seleção reinicia e modal bloqueia ambos');
    await t.restore();assert.equal(await t.save(),before);ok('ler e paginar não alteram o save');
    // Foco por teclado entre item, slot e equipamento.
    await t.pick(2);const first=await t.text();await t.key('ArrowRight');const second=await t.text();assert.notEqual(second,first);await t.key('ArrowLeft');assert.equal(await t.text(),first);
    await t.key('Tab');assert.match(await t.text(),/^Escolha um slot/);let rows=await t.rows();clean(rows);assert(rows.every(r=>r.color===rows[0].color));await t.shot('depois-ajuda-de-slot-'+label);
    await p.evaluate(()=>SceneManager._scene.setMode('equipment'));await p.waitForTimeout(100);rows=await t.rows();clean(rows);const gear=await p.evaluate(()=>{const i=SceneManager._scene._itemWindow.item();return DataManager.isItem(i)?null:i.name;});assert(gear);assert.equal(rows[0].text,gear);await t.shot('depois-equipamento-'+label);ok('ajuda acompanha setas, Tab, slots e equipamentos');
    await p.evaluate(()=>SceneManager._scene.setMode('inventory'));const now=await modals(t);if(old){assert.deepEqual(now,old);ok('comparação e confirmação de livro idênticas à base, pixel a pixel');}
    assert.equal(await p.evaluate(()=>Graphics._errorPrinter.innerHTML),'');assert.deepEqual(t.errors,[]);await t.context.close();return{label,checks,report};
}
(async()=>{fs.mkdirSync(out,{recursive:true});await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port+'/',browser=await chromium.launch({channel:'chrome',headless:true});
    try{const source=base&&execFileSync('git',['show',base+':'+PLUGIN],{cwd:root,encoding:'utf8',maxBuffer:32*1024*1024});
        const done=await Promise.allSettled([['816x624',{width:816,height:624}],['640x520',{width:640,height:520}]].map(v=>run(browser,url,v,source)));
        done.filter(r=>r.status==='rejected').forEach(r=>console.error(r.reason));assert(done.every(r=>r.status==='fulfilled'),'cenários com falha');
        const results=done.map(r=>r.value);fs.writeFileSync(path.join(out,'resultado.json'),JSON.stringify({browser:browser.version(),base,results,isolation:'Contextos descartáveis do Chrome; textos longos só em memória; nenhum save pessoal.',limits:'Não substitui aprovação visual do responsável.'},null,2)+'\n');
        console.log('PASS '+results.flatMap(r=>r.checks).length+' verificações da ajuda do inventário');
    }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;server.close();});
