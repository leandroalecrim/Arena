// Diário de MQ02 no fim de Fang Lair: conhecimento do jogador e encerramento.
// Só o modelo de leitura com estados controlados; não abre o jogo.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.join(__dirname,'..'),model=require('../js/plugins/MV_JournalModel.js');
const quests=JSON.parse(fs.readFileSync(path.join(root,'data/ArenaQuestJournal.json'),'utf8')).quests;
const mq01=quests.find(q=>q.id==='MQ01'),mq02=quests.find(q=>q.id==='MQ02');
const read=(stage,objectives,completed)=>model.entry(mq02,{stage,completed:!!completed,objectives:objectives||{}});
const current=e=>e.steps.filter(s=>!s.done).map(s=>s.id),shown=e=>[e.description,...e.steps.map(s=>s.text)].join('\n');
const threat=/Tharn|retalia|servo|ataque|emboscada|amea[cç]/i;

// 1. Etapa 100 antes da visão: só a saída, sem Tharn.
const before=read(100,{fangStaffPieceRecovered:true});
assert.equal(before.status,'Pendente');assert.deepEqual(current(before),['fang-tharn-vision']);
assert.equal(before.steps.at(-1).text,'Levar o fragmento à saída de Fang Lair.');assert.doesNotMatch(shown(before),threat);
for(const stage of [10,20,30,40,50,60,70,80,90])assert.doesNotMatch(shown(read(stage)),threat,'etapa '+stage);

// 2. Etapa 100 depois da visão: ameaça conhecida, retaliação é o passo atual.
const after=read(100,{fangStaffPieceRecovered:true,fangTharnVisionRead:true});
assert.equal(after.status,'Pendente');assert.deepEqual(current(after),['fang-retaliation']);
assert.match(after.steps.find(s=>s.id==='fang-tharn-vision').text,/Jagar Tharn apareceu/);
assert.match(after.steps.at(-1).text,/Superar a retaliação de Tharn/);

assert.doesNotMatch(before.description+after.description,/Venci o servo|caminho de volta/);

// 3. Etapa 110: histórico completo, inclusive em registro sem os objetivos finais.
for(const objectives of [{},{fangTharnVisionRead:true,fangRetaliationWon:true}]){
 const done=read(110,objectives,true);
 assert.match(done.description,/O caminho de volta a Rihad está livre pela saída da mina\.$/);
 // A vitória conclui a quest ainda dentro da mina: nada pode afirmar saída ou retorno já feitos.
 assert.doesNotMatch(shown(done),/Saí de Fang Lair|(Voltei|Retornei|Cheguei de volta) a Rihad/);
 assert.equal(done.steps.at(-1).text,'Superei a retaliação de Tharn e conservei o primeiro fragmento.');
 assert.equal(done.status,'Concluída');assert.deepEqual(current(done),[]);assert.deepEqual(done.steps.map(s=>s.id),mq02.steps.map(s=>s.id));
}

// 4. MQ01 não usa a condição nova: a revelação continua só por etapa.
assert(mq01.steps.every(s=>!('revealObjectiveId' in s)));
for(const stage of [10,20,30,40])assert.deepEqual(model.entry(mq01,{stage,completed:false,objectives:{}}).steps.map(s=>s.id),mq01.steps.filter(s=>s.revealAt<=stage).map(s=>s.id));
console.log('PASS diário MQ02: antes/depois da visão, conclusão e MQ01');
