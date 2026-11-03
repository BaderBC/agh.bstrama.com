import { courseData as D } from '../data/course.js';
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KEY='bhp-jutro-v2';let storageOK=true;
let state={read:[],mastery:{},attempts:[],sessions:{},activeKey:null,checks:{}};
try{const stored=JSON.parse(localStorage.getItem(KEY));if(stored&&Array.isArray(stored.read)&&stored.sessions)state={...state,...stored};else{const previous=JSON.parse(localStorage.getItem('bhp-jutro-v1'));if(Array.isArray(previous?.read))state.read=previous.read.filter(id=>D.modules.some(m=>m.id===id));}}catch{storageOK=false;}
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch{storageOK=false;}}
const questions=new Map(D.questions.map(q=>[q.id,q]));const modules=new Map(D.modules.map(m=>[m.id,m]));
const levelNames=['','Podstawy','Kolokwium','Trudniejsze'];
function rng(seed){return()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function shuffle(items,random=Math.random){const a=[...items];for(let i=a.length-1;i>0;i--){let j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
const exams=[];
for(let level=1;level<=3;level++){
 const allocations=[[7,7,6],[7,6,7],[6,7,7]],sets=[[],[],[]];
 ['b','e','r'].forEach((prefix,g)=>{
  const pool=shuffle(D.questions.filter(q=>q.level===level&&q.module.startsWith(prefix)),rng(level*17+prefix.charCodeAt(0)));
  const buckets=D.modules.filter(m=>m.id.startsWith(prefix)).map(m=>pool.filter(q=>q.module===m.id));
  const selected=[[],[],[]];
  for(const bucket of buckets){if(bucket.length>=3){for(let i=0;i<3;i++)selected[i].push(bucket.shift());}}
  const remaining=shuffle(buckets.flat(),rng(level*201+g));
  for(let i=0;i<3;i++)while(selected[i].length<allocations[i][g]&&remaining.length)selected[i].push(remaining.shift());
  selected.forEach((qs,i)=>sets[i].push(...qs.map(q=>q.id)));
 });
 sets.forEach((ids,i)=>exams.push({id:`l${level}v${i+1}`,level,variant:i+1,title:`${levelNames[level]} ${i+1}`,ids:shuffle(ids,rng(level*100+i))}));
}
const wrongIds=()=>Object.entries(state.mastery).filter(([id,v])=>questions.has(id)&&!v.correct).map(([id])=>id);
const current=()=>state.sessions[state.activeKey];
function navigate(route){if(location.hash.slice(1)===route)render();else location.hash=route;}
function questionSources(q){return (q.sources??[]).map(url=>`<a href="${esc(url)}" target="_blank" rel="noopener">${esc(new URL(url).hostname.replace('www.',''))}</a>`).join(', ');}
function activeResume(){return Object.values(state.sessions).filter(s=>!s.finished).sort((a,b)=>b.updatedAt-a.updatedAt)[0];}
function shell(body,route){
 const page=route.split('/')[0];
 const active=['tests','quiz','result','mistakes'].includes(page)?'tests':'course';
 return `${storageOK?'':'<p class="storage-note" role="alert">Postęp nie zapisuje się w tej przeglądarce.</p>'}
 <header class="header"><a class="site-name" href="/">agh.bstrama.com</a><nav aria-label="Nawigacja">${[['course','Kurs'],['tests','Testy']].map(([id,label])=>`<a href="#${id}" ${active===id?'aria-current="page"':''}>${label}</a>`).join('')}</nav></header>
 <main class="content">${body}</main>`;
}
function moduleCard(m,i){
 const done=state.read.includes(m.id);
 return `<a class="lesson-row" href="#lesson/${m.id}"><span class="row-index">${String(i+1).padStart(2,'0')}</span><span>${esc(m.title)}</span>${done?'<span class="done" aria-label="Ukończone">✓</span>':''}</a>`;
}
function coursePage(){
 return `<div class="page-heading"><h1>Kurs</h1>${state.read.length?`<span class="muted">${state.read.length}/${D.modules.length} ukończonych</span>`:''}</div>
 <div class="lesson-list">${D.modules.map(moduleCard).join('')}</div>
 <div class="page-links"><a href="#cheat">Skrót materiału</a></div>`;
}
function optionsHTML(q,order,selected,action){
 return `<div class="options">${order.map((original,i)=>{
  const locked=selected!==undefined;
  const cls=locked?(original===q.answer?'correct':original===selected?'wrong':'dim'):'';
  return `<button class="option ${cls}" data-action="${action}" data-choice="${original}" ${locked?'disabled':''}><span class="letter">${String.fromCharCode(65+i)}</span><span>${esc(q.options[original])}</span>${locked&&original===q.answer?'<span class="answer-mark" aria-label="Poprawna odpowiedź">✓</span>':''}</button>`;
 }).join('')}</div>`;
}
function feedback(q,selected){
 const good=selected===q.answer;
 return `<div class="feedback ${good?'good':'bad'}" role="status" tabindex="-1"><strong>${good?'Dobrze.':'Błędnie.'}</strong><p>${esc(q.explanation)}</p></div>${q.sources?.length?`<details class="sources"><summary>Źródła</summary><div>${questionSources(q)}</div></details>`:''}`;
}
function lessonPage(id){
 const m=modules.get(id);if(!m)return coursePage();
 const idx=D.modules.indexOf(m),q=D.questions.find(q=>q.module===id&&q.level===1),selected=state.checks[id];
 return `<article class="lesson"><p class="meta">Lekcja ${idx+1}/${D.modules.length}</p><h1>${esc(m.title)}</h1>
 <div class="abstract"><p class="meta">TL;DR</p><p>${esc(m.abstract)}</p></div>
 ${m.sections.map(section=>`<section class="lesson-section"><h2>${esc(section.title)}</h2><div class="rich">${section.body}</div></section>`).join('')}
 <details class="checkpoint" data-module="${id}" ${selected!==undefined?'open':''}><summary>Sprawdź się</summary><h2>${esc(q.question)}</h2>${optionsHTML(q,shuffle([0,1,2,3],rng(idx+71)),selected,'checkpoint')}${selected!==undefined?feedback(q,selected):''}${selected!==undefined?`<button class="text-button" data-action="checkpointReset" data-module="${id}">Jeszcze raz</button>`:''}</details>
 <div class="lesson-footer">${idx?`<a href="#lesson/${D.modules[idx-1].id}">Poprzednia lekcja</a>`:'<a href="#course">Wszystkie lekcje</a>'}<button class="button" data-action="nextLesson" data-module="${id}">${idx===D.modules.length-1?'Ukończ i przejdź do testów':state.read.includes(id)?'Następna lekcja':'Ukończ i dalej'}</button></div>
 ${m.references?.length?`<details class="sources"><summary>Źródła</summary><div>${m.references.map(r=>`<a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.title)}</a>`).join('<br>')}</div></details>`:''}</article>`;
}
function testsPage(level=2){
 const resume=activeResume(),errors=wrongIds().length;
 return `<div class="page-heading"><h1>Testy</h1></div><p class="muted intro">20 pytań. Jedna poprawna odpowiedź.</p>
 <div class="levels" role="group" aria-label="Poziom trudności">${[1,2,3].map(l=>`<button data-route="tests/${l}" aria-pressed="${level===l}">${levelNames[l]}</button>`).join('')}</div>
 ${resume&&!resume.examId.startsWith(`l${level}`)?`<p class="resume"><button class="text-button" data-action="resume" data-session="${resume.id}">Wznów: ${esc(resume.title.replace(' · ',' '))} (${Object.keys(resume.responses).length}/${resume.items.length})</button></p>`:''}
 <div class="test-list">${exams.filter(e=>e.level===level).map(e=>{
  const done=state.attempts.filter(a=>a.examId===e.id),best=done.length?Math.max(...done.map(a=>a.score)):null;
  const pending=Object.values(state.sessions).find(session=>session.examId===e.id&&!session.finished);
  return `<div class="test-row"><div>Zestaw ${e.variant}${pending?`<small>${Object.keys(pending.responses).length}/20 odpowiedzi</small>`:best!==null?`<small>Najlepiej: ${best}/20</small>`:''}</div><button class="text-button" data-action="start" data-exam="${e.id}" aria-label="${pending?'Kontynuuj':'Rozpocznij'} zestaw ${e.variant}">${pending?'Kontynuuj':done.length?'Jeszcze raz':'Rozpocznij'}</button></div>`;
 }).join('')}</div>
 ${errors?`<div class="page-links"><a href="#mistakes">Powtórz błędy (${errors})</a></div>`:''}
 ${state.attempts.length?`<details class="history"><summary>Historia wyników</summary>${state.attempts.slice(-9).reverse().map(a=>`<a class="history-row" href="#result/${a.id}"><span>${esc(a.title.replace(' · ',' '))}</span><span>${a.score}/${a.total}</span></a>`).join('')}</details>`:''}`;
}
function begin(examId,ids,title){const existing=Object.values(state.sessions).find(s=>s.examId===examId&&!s.finished);if(existing){state.activeKey=existing.id;save();navigate('quiz');return;}
 const id=`s${Date.now()}${Math.floor(Math.random()*1000)}`;const s={id,examId,title,items:ids.map(qid=>({id:qid,order:shuffle([0,1,2,3])})),responses:{},index:0,startedAt:Date.now(),updatedAt:Date.now(),finished:false};state.sessions[id]=s;state.activeKey=id;save();navigate('quiz');}
function quizPage(){
 const session=current();if(!session||session.finished)return testsPage();
 const item=session.items[session.index],q=questions.get(item.id),response=session.responses[session.index];
 return `<article class="quiz"><div class="quiz-meta"><span>${esc(session.title.replace(' · ',' '))}</span><span>${session.index+1}/${session.items.length}</span></div>
 <h1>${esc(q.question)}</h1>${optionsHTML(q,item.order,response?.selected,'answer')}${response?feedback(q,response.selected):''}
 ${response?`<div class="quiz-footer"><button class="button" data-action="nextQuestion">${session.index===session.items.length-1?'Wynik':'Następne pytanie'}</button></div>`:''}</article>`;
}
function answer(choice){const s=current();if(!s||s.finished||s.responses[s.index])return;const q=questions.get(s.items[s.index].id),correct=choice===q.answer;s.responses[s.index]={selected:choice,correct};s.updatedAt=Date.now();state.mastery[q.id]={correct,updatedAt:Date.now()};save();render(false);$('.feedback')?.focus({preventScroll:true});$('.feedback')?.scrollIntoView({behavior:'smooth',block:'nearest'});}
function finish(){const s=current();if(!s||s.finished)return;s.finished=true;s.updatedAt=Date.now();const score=Object.values(s.responses).filter(r=>r.correct).length;const a={id:s.id,examId:s.examId,title:s.title,total:s.items.length,score,endedAt:Date.now(),duration:Date.now()-s.startedAt};state.attempts.push(a);save();navigate(`result/${s.id}`);}
function resultPage(id){
 const session=state.sessions[id],attempt=state.attempts.find(a=>a.id===id);if(!attempt||!session)return testsPage();
 const pct=Math.round(attempt.score/attempt.total*100),bad=session.items.filter((_,i)=>!session.responses[i]?.correct);
 return `<p class="meta">${esc(attempt.title.replace(' · ',' '))}</p><div class="page-heading result-score"><h1>${attempt.score}/${attempt.total}</h1><span class="muted">${pct}%</span></div>
 <div class="actions">${bad.length?`<button class="button" data-action="reviewSet" data-session="${id}">Powtórz błędy (${bad.length})</button>`:`<button class="button" data-action="retry" data-session="${id}">Jeszcze raz</button>`}<a href="#tests">Inny test</a></div>
 <section class="answers"><h2>Odpowiedzi</h2>${session.items.map((item,i)=>{
  const q=questions.get(item.id),r=session.responses[i];
  return `<details class="answer-detail"><summary><span class="result-mark ${r?.correct?'good':'bad'}" aria-label="${r?.correct?'Dobrze':'Błędnie'}">${r?.correct?'✓':'×'}</span><span>${esc(q.question)}</span></summary><div class="answer-body">${!r?.correct?`<p class="muted">Twoja odpowiedź: ${esc(q.options[r?.selected])}</p>`:''}<p><strong>Poprawna:</strong> ${esc(q.options[q.answer])}</p><p>${esc(q.explanation)}</p><a href="#lesson/${q.module}">Wróć do lekcji</a><div class="source-text">${questionSources(q)}</div></div></details>`;
 }).join('')}</section>`;
}
function mistakesPage(){
 const ids=wrongIds();
 return `<div class="page-heading"><h1>Błędy</h1>${ids.length?`<button class="button" data-action="reviewAll">Powtórz (${ids.length})</button>`:''}</div>
 ${ids.length?`<div class="answers">${ids.map(id=>{const q=questions.get(id);return `<details class="answer-detail"><summary>${esc(q.question)}</summary><div class="answer-body"><p><strong>Poprawna:</strong> ${esc(q.options[q.answer])}</p><p>${esc(q.explanation)}</p><a href="#lesson/${q.module}">Wróć do lekcji</a><div class="source-text">${questionSources(q)}</div></div></details>`;}).join('')}</div>`:'<p class="muted">Brak pytań do powtórki.</p>'}
 <div class="page-links"><a href="#tests">Wszystkie testy</a></div>`;
}
function cheatPage(){
 return `<div class="page-heading"><h1>Skrót materiału</h1><button class="text-button print-button" data-action="print">Drukuj</button></div><div class="revision">${D.modules.map(m=>`<section><h2><a href="#lesson/${m.id}">${esc(m.title)}</a></h2><p>${esc(m.abstract)}</p></section>`).join('')}</div>`;
}
function render(scroll=true){const route=location.hash.slice(1)||'course';const [page,arg]=route.split('/');let body;switch(page){case'lesson':body=lessonPage(arg);break;case'tests':body=testsPage([1,2,3].includes(Number(arg))?Number(arg):2);break;case'quiz':body=quizPage();break;case'result':body=resultPage(arg);break;case'mistakes':body=mistakesPage();break;case'cheat':body=cheatPage();break;default:body=coursePage();}$('#app').innerHTML=shell(body,route);document.title=`${({course:'Kurs',lesson:modules.get(arg)?.title,tests:'Testy',quiz:'Test w toku',result:'Twój wynik',mistakes:'Moje błędy',cheat:'Ściąga'})[page]||'Kurs'} | BHP`;if(scroll)window.scrollTo(0,0);}
document.addEventListener('click',e=>{const route=e.target.closest('[data-route]');if(route){navigate(route.dataset.route);return;}const el=e.target.closest('[data-action]');if(!el||el.disabled)return;const a=el.dataset.action;if(a==='start'){const exam=exams.find(x=>x.id===el.dataset.exam);begin(exam.id,exam.ids,exam.title);}else if(a==='answer')answer(Number(el.dataset.choice));else if(a==='nextQuestion'){const s=current();if(!s?.responses[s.index])return;if(s.index===s.items.length-1)finish();else{s.index++;s.updatedAt=Date.now();save();render();}}else if(a==='resume'){state.activeKey=el.dataset.session;save();navigate('quiz');}else if(a==='retry'){const s=state.sessions[el.dataset.session];begin(s.examId,s.items.map(i=>i.id),s.title);}else if(a==='reviewAll'){begin(`review-${Date.now()}`,shuffle(wrongIds()),'Powtórka błędów');}else if(a==='reviewSet'){const s=state.sessions[el.dataset.session];begin(`review-${Date.now()}`,shuffle(s.items.filter((_,i)=>!s.responses[i]?.correct).map(i=>i.id)),'Powtórka błędów');}else if(a==='mark'||a==='nextLesson'){const id=el.dataset.module;if(!state.read.includes(id))state.read.push(id);save();if(a==='nextLesson'){const idx=D.modules.findIndex(m=>m.id===id);navigate(idx<D.modules.length-1?`lesson/${D.modules[idx+1].id}`:'tests');}else render(false);}else if(a==='checkpoint'){const id=el.closest('[data-module]').dataset.module;if(state.checks[id]!==undefined)return;const q=D.questions.find(q=>q.module===id&&q.level===1),choice=Number(el.dataset.choice);state.checks[id]=choice;state.mastery[q.id]={correct:choice===q.answer,updatedAt:Date.now()};save();render(false);$('.feedback')?.focus({preventScroll:true});$('.feedback')?.scrollIntoView({behavior:'smooth',block:'nearest'});}else if(a==='checkpointReset'){delete state.checks[el.dataset.module];save();render(false);}else if(a==='print')window.print();});
document.addEventListener('keydown',e=>{if(location.hash!=='#quiz'||e.altKey||e.ctrlKey||e.metaKey||['INPUT','TEXTAREA'].includes(document.activeElement?.tagName))return;const s=current();if(!s||s.finished)return;if(['1','2','3','4'].includes(e.key)&&!s.responses[s.index]){e.preventDefault();answer(s.items[s.index].order[Number(e.key)-1]);}else if(e.key==='Enter'&&s.responses[s.index]&&document.activeElement?.tagName!=='BUTTON'){e.preventDefault();$('[data-action="nextQuestion"]')?.click();}});
window.addEventListener('hashchange',()=>render());
render();
