import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import { courseData } from './src/data/course.js';
const appCode=fs.readFileSync(new URL('./src/scripts/app.js',import.meta.url),'utf8')
 .replace("import { courseData as D } from '../data/course.js';", 'const D = globalThis.courseData;');
const memory=new Map();
const legacyState={read:['b1','removed'],mastery:{bq01:{correct:true}},attempts:[{id:'old'}],sessions:{old:{id:'old'}},activeKey:'old',checks:{b1:0}};
memory.set('bhp-jutro-v1',JSON.stringify(legacyState));
function create(){
 const events={},elements=new Map();let scrolls=0;
 const el=selector=>{if(!elements.has(selector))elements.set(selector,{innerHTML:'',textContent:'',focus(){},scrollIntoView(){},click(){}});return elements.get(selector);};
 const ctx={window:{scrollTo(){scrolls++;},addEventListener:(n,fn)=>events[n]=fn,print(){}},document:{querySelector:el,addEventListener:(n,fn)=>events[n]=fn,activeElement:{tagName:'BODY'},title:''},location:{hash:''},localStorage:{getItem:k=>memory.get(k)??null,setItem:(k,v)=>memory.set(k,v)},setInterval(){},console,Date,Math,Map,Set,URL};
 ctx.courseData=structuredClone(courseData);
 vm.createContext(ctx);vm.runInContext(appCode+'\nglobalThis.T={D,exams,questions,modules,get state(){return state},begin,answer,finish,render,current,navigate,wrongIds,coursePage,lessonPage,testsPage,quizPage,resultPage,mistakesPage,cheatPage,save};',ctx);
 return{ctx,T:ctx.T,run:s=>vm.runInContext(s,ctx),html:()=>el('#app').innerHTML,events};
}
const env=create(),{T,ctx,run}=env;
assert.deepEqual(Array.from(T.state.read),['b1'],'Keep completed lessons when question bank changes');
assert.equal(Object.keys(T.state.sessions).length,0,'Do not apply old responses to rewritten questions');
assert.equal(T.state.attempts.length,0);
assert.equal(Object.keys(T.state.mastery).length,0);
assert.equal(Object.keys(T.state.checks).length,0);
assert.equal(memory.get('bhp-jutro-v1'),JSON.stringify(legacyState),'Leave legacy data intact');
assert.equal(T.D.modules.length,12);assert.equal(T.D.questions.length,180);assert.equal(new Set(T.D.questions.map(q=>q.id)).size,180);
const presentationReference=/\b(slajd\w*|prezentac\w*|wykład\w*)/iu;
for(const m of T.D.modules){assert.ok(m.sections.length>=1);assert.ok(m.abstract?.trim().length>20,`${m.id}: missing abstract`);assert.ok(m.abstract.trim().split(/\s+/).length<=65,`${m.id}: abstract too long`);assert.ok(m.pages.every(n=>Number.isInteger(n)&&n>=1&&n<=152));assert.ok(!m.sections.some(s=>s.body.includes('undefined')));assert.ok(!presentationReference.test([m.abstract,...m.sections.flatMap(s=>[s.title,s.body])].join(' ')),`${m.id}: presentation reference`);}
for(const q of T.D.questions){assert.equal(q.options.length,4,q.id);assert.equal(new Set(q.options).size,4,q.id);assert.ok([0,1,2,3].includes(q.answer),q.id);assert.ok([1,2,3].includes(q.level));assert.ok(T.modules.has(q.module));assert.ok(q.explanation.length>35);assert.ok(q.pages.length>0||q.sources?.length>0,`${q.id}: missing evidence`);assert.ok(!presentationReference.test([q.question,...q.options,q.explanation].join(' ')),`${q.id}: presentation reference`);}
assert.equal(new Set(T.D.questions.map(q=>q.question.toLowerCase().trim())).size,180,'Duplicate questions');
for(const m of T.D.modules)for(let level=1;level<=3;level++)assert.ok(T.D.questions.filter(q=>q.module===m.id&&q.level===level).length>=3,`${m.id}: not enough level ${level} questions`);
for(let level=1;level<=3;level++){assert.equal(T.D.questions.filter(q=>q.level===level).length,60);const exams=T.exams.filter(e=>e.level===level);assert.equal(exams.length,3);assert.equal(new Set(exams.flatMap(e=>e.ids)).size,60);for(const e of exams){assert.equal(e.ids.length,20);assert.ok(e.ids.every(id=>T.questions.get(id).level===level));}}
for(const m of T.D.modules){const html=T.lessonPage(m.id);assert.ok(html.includes(m.title));assert.ok(html.includes('TL;DR'));assert.ok(html.indexOf('class="abstract"')<html.indexOf('class="lesson-section"'));}for(let l=1;l<=3;l++)assert.ok(T.testsPage(l).includes('20 pytań'));
T.begin(T.exams[0].id,T.exams[0].ids,T.exams[0].title);ctx.location.hash='#quiz';T.render();
assert.equal(T.current().items.length,20);
const first=T.questions.get(T.current().items[0].id);T.answer((first.answer+1)%4);assert.equal(T.current().responses[0].correct,false);assert.ok(env.html().includes('Błędnie.'));assert.ok(T.wrongIds().includes(first.id));T.answer(first.answer);assert.equal(T.current().responses[0].correct,false,'Answer must lock');
for(let i=1;i<20;i++){run(`state.sessions[state.activeKey].index=${i}`);const q=T.questions.get(T.current().items[i].id);T.answer(q.answer);assert.equal(T.current().responses[i].correct,true);}
T.finish();assert.equal(T.state.attempts.length,1);assert.equal(T.state.attempts[0].score,19);assert.equal(T.state.attempts[0].total,20);assert.ok(T.resultPage(T.state.attempts[0].id).includes('95%'));T.finish();assert.equal(T.state.attempts.length,1,'Cannot double count attempt');
assert.ok(T.mistakesPage().includes(first.question.replaceAll('&','&amp;')));
T.begin('review',[first.id],'Powtórka');ctx.location.hash='#quiz';T.answer(first.answer);assert.equal(T.wrongIds().length,0);T.finish();assert.equal(T.state.attempts.at(-1).score,1);
T.begin(T.exams[1].id,T.exams[1].ids,T.exams[1].title);const id=T.current().id;const q=T.questions.get(T.current().items[0].id);T.answer(q.answer);T.navigate('course');T.begin(T.exams[1].id,T.exams[1].ids,T.exams[1].title);assert.equal(T.current().id,id,'Resume keeps same session');assert.equal(Object.keys(T.current().responses).length,1);
T.save();const restored=create();assert.equal(restored.T.current().id,id);assert.equal(Object.keys(restored.T.current().responses).length,1);assert.equal(restored.T.state.attempts.length,2);
for(const route of ['course','tests/1','tests/2','tests/3','mistakes','cheat','lesson/b1','lesson/e4','lesson/r4',`result/${T.state.attempts[0].id}`]){ctx.location.hash='#'+route;T.render();assert.ok(env.html().includes('<main class="content">'));assert.ok(!env.html().includes('undefined'),route);assert.ok(!env.html().includes('NaN'),route);}
console.log('PASS: 180 unique questions, 12 modules, 9 disjoint exams, grading, locked answers, scoring, mistakes recovery, resuming, local persistence and all views.');
console.log('Correct answer distribution:',T.D.questions.reduce((a,q)=>(a[q.answer]++,a),[0,0,0,0]));
console.log('Exam topic coverage:',T.exams.map(e=>({id:e.id,modules:new Set(e.ids.map(id=>T.questions.get(id).module)).size})));
