// theme
const root=document.documentElement;
const saved=localStorage.getItem('pe-theme');
if(saved==='dark') root.setAttribute('data-theme','dark');
function bind(id,fn){const el=document.getElementById(id); if(el) el.addEventListener('click',fn);}
bind('themeBtn',()=>{const d=root.getAttribute('data-theme')==='dark';if(d)root.removeAttribute('data-theme');else root.setAttribute('data-theme','dark');localStorage.setItem('pe-theme',d?'light':'dark');});

// mobile drawer
bind('burger',()=>{document.getElementById('drawer').classList.add('open');document.getElementById('scrim').classList.add('open');});
bind('scrim',()=>{document.getElementById('drawer').classList.remove('open');document.getElementById('scrim').classList.remove('open');});

// language toggle (visual + swaps elements carrying data-pa / data-en)
let lang=localStorage.getItem('pe-lang')||'en';
function applyLang(){
  document.querySelectorAll('[data-pa]').forEach(el=>{const v=lang==='pa'?el.getAttribute('data-pa'):el.getAttribute('data-en');if(v!==null)el.textContent=v;});
  document.querySelectorAll('.strip .lang span').forEach((s,i)=>s.classList.toggle('on',(i===0)===(lang==='pa')));
}
bind('langToggle',()=>{lang=lang==='pa'?'en':'pa';localStorage.setItem('pe-lang',lang);applyLang();});
document.addEventListener('DOMContentLoaded',applyLang);

// search
const IDX=window.PE_INDEX||[];
const modal=document.getElementById('searchModal');
const mIn=document.getElementById('mInput');
const mRes=document.getElementById('mRes');
function openSearch(){if(!modal)return;modal.classList.add('open');mIn.focus();renderSearch('');}
function closeSearch(){if(modal)modal.classList.remove('open');}
document.querySelectorAll('[data-search]').forEach(el=>el.addEventListener('click',openSearch));
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key==='k'){e.preventDefault();openSearch();}if(e.key==='Escape')closeSearch();});
if(modal)modal.addEventListener('click',e=>{if(e.target===modal)closeSearch();});
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function renderSearch(q){
  q=q.trim().toLowerCase();
  const hits=IDX.filter(x=>!q||x.t.toLowerCase().includes(q)||x.k.toLowerCase().includes(q)).slice(0,9);
  mRes.innerHTML=hits.length?hits.map(h=>`<a href="${h.u}"><span style="font-size:17px">${h.i||'📄'}</span><span>${esc(h.t)}</span><span class="k">${h.k}</span></a>`).join(''):`<div style="padding:18px;color:var(--mut);font-size:14px">No matches. Try a class, subject or page name.</div>`;
}
if(mIn)mIn.addEventListener('input',e=>renderSearch(e.target.value));

// home hero card: class 6-10 + subject switching (in-page, no redirects)
(function(){
const slotBox=document.getElementById('slotBox');
if(slotBox){
  const ICONS={
    Math:{bg:'#FFF1E2',c:'#C2570B',d:'M3 20 21 4v16H3z'},
    Science:{bg:'#E7F7EF',c:'#16814F',d:'M10 3h4v5l4.5 9A3 3 0 0 1 15.8 21H8.2a3 3 0 0 1-2.7-4L10 8V3z'},
    English:{bg:'#EAF1FB',c:'#2C5EA8',d:'M4 5c3-1.6 6-1.6 8 0 2-1.6 5-1.6 8 0v13c-3-1.6-6-1.6-8 0-2-1.6-5-1.6-8 0V5z'},
    Punjabi:{bg:'#F3EDFB',c:'#6B3FB5',d:'M4 5c3-1.6 6-1.6 8 0 2-1.6 5-1.6 8 0v13c-3-1.6-6-1.6-8 0-2-1.6-5-1.6-8 0V5z'},
    SST:{bg:'#FDF3E7',c:'#A96A12',d:'M12 2a10 10 0 1 0 .01 20.01A10 10 0 0 0 12 2zm0 3.4c2.3 0 4 3 4 6.6s-1.7 6.6-4 6.6-4-3-4-6.6 1.7-6.6 4-6.6z'},
    Hindi:{bg:'#FBEAEA',c:'#B23A3A',d:'M4 5c3-1.6 6-1.6 8 0 2-1.6 5-1.6 8 0v13c-3-1.6-6-1.6-8 0-2-1.6-5-1.6-8 0V5z'},
    Computer:{bg:'#E9F0FA',c:'#2F6BB0',d:'M4 4h16v11H4zM9 19h6l.6 2H8.4z'}
  };
  const TYPES=['Revision slides','Notes + worksheet','Reading comprehension','Practice test','Concept map','Chapter summary'];
  const SUBJ=['Math','Science','English','Punjabi','SST','Hindi','Computer'];
  const SUBJ9={Math:'subject-9-math.html',Science:'subject-9-science.html',English:'subject-9-english.html'};
  let curC=9,curS='';
  function hrefFor(c,s){if(c===9&&SUBJ9[s])return SUBJ9[s];return 'class-'+c+'.html';}
  function slotHTML(c,s,i){
    const ic=ICONS[s],ch=(c*2+i)%16+3,size=(1.8+((c*7+i*13)%40)/10).toFixed(1);
    const when=i===2?'Yesterday':'Today';
    const files=i===1?'2 files':'1 file';
    const title=s+' · Ch '+ch+' — '+TYPES[(c+i)%TYPES.length];
    return '<a class="slot" href="'+hrefFor(c,s)+'"><div class="ic" style="background:'+ic.bg+';color:'+ic.c+'"><svg viewBox="0 0 24 24" width="22" height="22"><path d="'+ic.d+'" fill="currentColor"/></svg></div><div class="m"><b>'+title+'</b><span>'+when+' · '+files+' · '+size+' MB</span></div><div class="dl">Get ↓</div></a>';
  }
  function renderSlots(){
    const list=curS?[curS]:SUBJ.slice(0,3);
    slotBox.innerHTML=list.map(function(s,i){return slotHTML(curC,s,i);}).join('');
  }
  function swap(){slotBox.classList.add('fading');setTimeout(function(){renderSlots();slotBox.classList.remove('fading');},180);}
  document.querySelectorAll('#classChips .chip').forEach(function(ch){
    ch.addEventListener('click',function(){
      if(ch.dataset.c==curC)return;
      document.querySelectorAll('#classChips .chip').forEach(function(x){x.classList.remove('on');});
      ch.classList.add('on');curC=+ch.dataset.c;
      document.getElementById('todayTitle').textContent='Class '+curC+' · Today';swap();
    });
  });
  document.querySelectorAll('#subjChips .chip').forEach(function(ch){
    ch.addEventListener('click',function(){
      if(ch.dataset.s===curS)return;
      document.querySelectorAll('#subjChips .chip').forEach(function(x){x.classList.remove('on');});
      ch.classList.add('on');curS=ch.dataset.s;swap();
    });
  });
}
// subject pages: working filter chips + jump links
const resList=document.getElementById('resList');
if(resList){
  const chips=document.querySelectorAll('.chip[data-filter]');
  const rows=Array.prototype.slice.call(resList.querySelectorAll('.row'));
  function applyFilter(k){
    rows.forEach(function(r){r.classList.toggle('hidden',!!k&&!!r.dataset.kind&&r.dataset.kind!==k);});
    chips.forEach(function(c){c.classList.toggle('on',c.dataset.filter===k);});
  }
  chips.forEach(function(c){c.addEventListener('click',function(){applyFilter(c.classList.contains('on')?'':c.dataset.filter);});});
  document.querySelectorAll('[data-jump]').forEach(function(a){
    a.addEventListener('click',function(e){e.preventDefault();applyFilter(a.dataset.jump);resList.scrollIntoView({behavior:'smooth'});});
  });
}
})();
