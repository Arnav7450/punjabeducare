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
let lang=localStorage.getItem('pe-lang')||'pa';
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
