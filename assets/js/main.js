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
let sel=-1,cur=[];
function openSearch(){if(!modal)return;modal.classList.add('open');document.body.style.overflow='hidden';mIn.focus();renderSearch(mIn.value||'');}
function closeSearch(){if(modal)modal.classList.remove('open');document.body.style.overflow='';sel=-1;}
document.querySelectorAll('[data-search]').forEach(function(el){el.addEventListener('click',openSearch);});
document.addEventListener('keydown',function(e){
  if((e.metaKey||e.ctrlKey)&&e.key==='k'){e.preventDefault();openSearch();}
  if(e.key==='Escape')closeSearch();
  if(modal&&modal.classList.contains('open')){
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();moveSel(e.key==='ArrowDown'?1:-1);}
    if(e.key==='Enter'&&sel>=0&&cur[sel]){e.preventDefault();cur[sel]._go();}
  }
});
if(modal)modal.addEventListener('click',function(e){if(e.target===modal)closeSearch();});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]);});}
function rank(x,q){
  const t=(x.t||'').toLowerCase(),k=(x.k||'');
  if(!q)return 2;
  let s=0;
  if(t.startsWith(q))s+=100;
  try{const re=new RegExp('(^|\\W)'+q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'));if(re.test(t))s+=40;}catch(e){}
  if(t.includes(q))s+=25;
  if(k.includes(q))s+=8;
  return s;
}
function moveSel(d){if(!cur.length)return;sel=(sel+d+cur.length)%cur.length;const as=mRes.querySelectorAll('a');as.forEach(function(el,idx){el.classList.toggle('sel',idx===sel);});if(as[sel])as[sel].scrollIntoView({block:'nearest'});}
function renderSearch(q){
  q=q.trim().toLowerCase();
  const scored=IDX.map(function(x){return{x:x,s:rank(x,q)};}).filter(function(o){return o.s>0;}).sort(function(a,b){return b.s-a.s;}).slice(0,12);
  cur=scored.map(function(o){return o.x;});sel=cur.length?0:-1;
  if(!cur.length){mRes.innerHTML='<div style="padding:18px;color:var(--mut);font-size:14px">No matches. Try a subject, chapter, class or book name.</div>';return;}
  mRes.innerHTML=cur.map(function(h,i){return '<a href="'+h.u+'" '+(h.f?'data-file="'+h.f+'" data-fk="'+(h.fk||'file')+'" ':'')+'data-title="'+esc(h.t)+'" class="mslot'+(i===sel?' sel':'')+'"><span class="mi">'+(h.i||'📄')+'</span><span class="mt">'+esc(h.t)+'</span><span class="k">'+esc(h.ty||'')+'</span></a>';}).join('');
  cur.forEach(function(h,k){const el=mRes.children[k];if(el)el._go=function(){if(h.f){openPv(h.fk||'file',h.f,h.t);closeSearch();}else{closeSearch();location.href=h.u;}};});
}
if(mIn)mIn.addEventListener('input',function(e){renderSearch(e.target.value);});
if(modal)modal.addEventListener('click',function(e){const a=e.target.closest('a.mslot');if(a){e.preventDefault();const idx=Array.prototype.indexOf.call(mRes.children,a);if(cur[idx])cur[idx]._go();}});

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

// in-page document viewer (books, solutions, notes open here instead of leaving the site)
let pv=null,lastFocus=null;
function ensurePv(){if(pv)return;pv=document.createElement('div');pv.id='peViewer';pv.innerHTML='<div class="pback"></div><div class="pbox" role="dialog" aria-modal="true" aria-label="Document viewer"><div class="phead"><b id="pvTitle"></b><a id="pvOpen" href="#" target="_blank" rel="noopener">Open in Drive ↗</a><button id="pvClose" aria-label="Close viewer">✕</button></div><iframe id="pvFrame" title="Document viewer"></iframe></div>';document.body.appendChild(pv);pv.querySelector('.pback').addEventListener('click',closePv);pv.querySelector('#pvClose').addEventListener('click',closePv);}
function openPv(kind,id,title){if(kind==='folder'){window.open('https://drive.google.com/drive/folders/'+id,'_blank','noopener');return;}ensurePv();lastFocus=document.activeElement;pv.querySelector('#pvTitle').textContent=title||'Document';pv.querySelector('#pvFrame').src='https://drive.google.com/file/d/'+id+'/preview';pv.querySelector('#pvOpen').href='https://drive.google.com/file/d/'+id+'/view';pv.classList.add('open');document.body.style.overflow='hidden';pv.querySelector('#pvClose').focus();}
function closePv(){if(!pv||!pv.classList.contains('open'))return;pv.classList.remove('open');pv.querySelector('#pvFrame').src='about:blank';document.body.style.overflow='';if(lastFocus&&lastFocus.focus)lastFocus.focus();}
document.addEventListener('keydown',function(e){if(e.key==='Escape')closePv();});
document.addEventListener('click',function(e){const a=e.target.closest('[data-file],[data-folder]');if(!a)return;if(a.dataset.folder){e.preventDefault();openPv('folder',a.dataset.folder);return;}e.preventDefault();closeSearch();openPv('file',a.dataset.file,a.getAttribute('data-title')||a.textContent.trim().slice(0,90));});

// scroll reveals (Apple-style; disabled for reduced motion, content always visible without JS)
document.documentElement.classList.add('js');
(function(){
  try{if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;}catch(e){return;}
  const pick=[];
  document.querySelectorAll('main .phero .wrap > *, main .sec .wrap > *, main .dgrid > *').forEach(function(el){pick.push(el);});
  document.querySelectorAll('main .rows').forEach(function(r){Array.prototype.slice.call(r.children,0,20).forEach(function(el){pick.push(el);});});
  const seen=new Set();
  pick.forEach(function(el,i){if(!el||seen.has(el)||el.tagName==='SCRIPT')return;seen.add(el);el.classList.add('rv');el.style.setProperty('--d',Math.min((i%12)*60,420)+'ms');});
  const io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});},{threshold:.08,rootMargin:'0px 0px -6% 0px'});
  seen.forEach(function(el){io.observe(el);});
})();
// sticky frosted nav
(function(){const nav=document.querySelector('nav.main');if(nav&&nav.parentElement&&nav.parentElement!==document.body)nav.parentElement.classList.add('sticknav');})();
