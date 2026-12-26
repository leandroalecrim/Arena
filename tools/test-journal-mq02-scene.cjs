// Focal MQ02 journal scene check. Fresh Chrome context + private server + RAM fixture.
// No campaign walkthrough, personal saves, or normal save/load. Output path is explicit.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'..'),out=path.resolve(process.argv[2]||path.join(root,'tmp/journal-mq02-scene'));
const mime={'.html':'text/html','.js':'application/javascript','.json':'application/json','.css':'text/css','.png':'image/png'};
const server=http.createServer((req,res)=>{const name=decodeURIComponent(req.url.split('?')[0]);const file=path.resolve(root,'.'+(name.endsWith('/')?name+'index.html':name));
 if(!file.startsWith(root+path.sep)){res.writeHead(403);res.end();return;}
 fs.readFile(file,(e,b)=>{res.writeHead(e?404:200,{'Content-Type':mime[path.extname(file)]||'application/octet-stream'});res.end(b);});});
const active=e=>e.steps.filter(s=>!s.done).map(s=>s.id),text=e=>[e.description,...e.steps.map(s=>s.text)].join('\n');
(async()=>{
 fs.mkdirSync(out,{recursive:true});let browser;const checks=[],states={},errors=[],missing=[];
 try{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));browser=await chromium.launch({channel:'chrome',headless:true});
  const context=await browser.newContext({viewport:{width:1100,height:850}}),p=await context.newPage();p.setDefaultTimeout(20000);
  p.on('pageerror',e=>errors.push(e.message));p.on('response',r=>{if(r.status()>=400)missing.push(r.url());});
  await p.goto('http://127.0.0.1:'+server.address().port+'/');
  await p.waitForFunction(()=>window.ArenaQuestJournal&&SceneManager._scene instanceof Scene_Title&&SceneManager._scene._commandWindow.isOpenAndActive());
  await p.evaluate(()=>ArenaRihad.preview());
  const map=()=>p.waitForFunction(()=>SceneManager._scene instanceof Scene_Map&&SceneManager._scene.isActive()&&!$gamePlayer.isTransferring());
  await map();assert.equal(await p.evaluate(()=>DataManager.saveGame(19)),false,'RAM must block normal saves');
  const fixture=(stage,objectives,completed=false)=>p.evaluate(([stage,objectives,completed])=>ArenaPersistence.setQuest('MQ02',stage,objectives,completed),[stage,objectives,completed]);
  const snapshot=()=>p.evaluate(()=>JsonEx.stringify({persistent:$gameSystem._persistentState,party:$gameParty,actors:$gameActors,selfSwitches:$gameSelfSwitches}));
  const open=async()=>{await p.evaluate(()=>ArenaQuests.openJournal());await p.waitForFunction(()=>SceneManager._scene.constructor.name==='Scene_ArenaJournal'&&SceneManager._scene.isActive());};
  const inspect=()=>p.evaluate(()=>ArenaQuestJournal.inspect());
  const click=async id=>{const v=await inspect(),target=v.targets.find(t=>t.id===id);assert(target,'Missing UI target '+id);const box=await p.locator('#GameCanvas').boundingBox();await p.mouse.click(box.x+(target.rect.x+target.rect.w/2)*box.width/v.screen[0],box.y+(target.rect.y+target.rect.h/2)*box.height/v.screen[1]);await p.waitForTimeout(160);};
  const shot=async name=>{await p.evaluate(()=>{const j=SceneManager._scene._journal;j.setOffset('steps',j._panels.steps.max);});await p.waitForTimeout(100);await p.locator('#GameCanvas').screenshot({path:path.join(out,name+'.png')});};
  await fixture(100,{fangStaffPieceRecovered:true});const initial=await snapshot();await open();await click('filter:all');await click('quest:MQ02');
  let v=await inspect();assert.equal(v.entry.id,'MQ02');assert.deepEqual(active(v.entry),['fang-tharn-vision']);assert.doesNotMatch(text(v.entry),/Tharn|retalia|servo|ataque|emboscada|amea[cç]/i);
  assert(v.blocks.steps.some(b=>b.lines.join(' ').includes('Levar o fragmento à saída de Fang Lair.')));
  states.before=v.entry;await shot('etapa100-antes');assert.equal(await snapshot(),initial);checks.push('Stage100 before vision: only exit objective, no threat spoiler, rendered blocks and read-only UI');
  await fixture(100,{fangStaffPieceRecovered:true,fangTharnVisionRead:true});const afterFixture=await snapshot();
  await p.waitForFunction(()=>ArenaQuestJournal.inspect().entry.steps.some(s=>s.id==='fang-retaliation'&&!s.done));v=await inspect();assert.deepEqual(active(v.entry),['fang-retaliation']);assert(v.blocks.steps.some(b=>b.lines.join(' ').includes('Superar a retaliação de Tharn')));
  assert.equal(await p.evaluate(()=>ArenaQuests.snapshot('MQ02').stage),100);states.after=v.entry;await shot('etapa100-depois');assert.equal(await snapshot(),afterFixture);checks.push('Objective-only change refreshes open scene at the same stage100, without quest effects');
  await p.keyboard.press('Escape',{delay:85});await map();await open();v=await inspect();assert.deepEqual(v.entry,states.after);assert.equal(v.filter,'all');assert.equal(v.selected,'MQ02');assert.equal(await snapshot(),afterFixture);checks.push('Close/reopen preserves selection/filter and reflects vision at stage100');
  await fixture(110,{fangTharnVisionRead:true,fangRetaliationWon:true},true);const doneFixture=await snapshot();await click('filter:complete');await click('quest:MQ02');v=await inspect();assert.equal(v.entry.id,'MQ02');assert.equal(v.entry.status,'Concluída');assert.deepEqual(active(v.entry),[]);
  assert.match(v.entry.description,/O caminho de volta a Rihad está livre pela saída da mina\.$/);assert.doesNotMatch(text(v.entry),/Saí de Fang Lair|(Voltei|Retornei|Cheguei de volta) a Rihad/);
  assert.equal(v.entry.steps.at(-1).text,'Superei a retaliação de Tharn e conservei o primeiro fragmento.');states.completed=v.entry;await shot('etapa110');assert.equal(await snapshot(),doneFixture);checks.push('Completed110 text keeps the player inside the mine; completed filter and all steps readable');
  await fixture(110,{},true);const legacyFixture=await snapshot();await p.waitForTimeout(150);v=await inspect();assert.deepEqual(v.entry,states.completed);assert.equal(await snapshot(),legacyFixture);states.legacyWithoutFinalObjectives=v.entry;checks.push('Controlled completed110 record without final objectives keeps complete history; not a historical save');
  await click('filter:pending');v=await inspect();assert(!v.quests.includes('MQ02'));await click('filter:complete');assert((await inspect()).quests.includes('MQ02'));await p.keyboard.press('Escape',{delay:85});await map();assert.equal(await snapshot(),legacyFixture);checks.push('Filters, keyboard cancellation and read-only navigation remain intact');
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  fs.writeFileSync(path.join(out,'resultado.json'),JSON.stringify({browser:await browser.version(),checks,states,errors,missing,isolation:'Disposable context/private origin; synthetic ArenaRihad.preview RAM state only; no personal or historical save; normal save blocked',limits:['No full Fang Lair/campaign test','No owner manual approval','No physical touch/device test','Scene reads existing objectives; no progression effect exercised']},null,2)+'\n');
  console.log('PASS MQ02 journal scene: '+checks.length+' focal checks');
 }finally{if(browser)await browser.close();await new Promise(resolve=>server.close(resolve));}
})().catch(e=>{console.error(e);process.exitCode=1;});
