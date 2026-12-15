/* Subject dossier upgrade: accent identity, working filters, progress */
(function(){
  var body=document.body;
  var acc=body.getAttribute('data-accent')||'#2563EB';
  var name=(body.getAttribute('data-subject')||'').trim();
  var root=document.documentElement;
  function soft(h,a){var n=h.replace('#','');if(n.length===3)n=n[0]+n[0]+n[1]+n[1]+n[2]+n[2];return 'rgba('+parseInt(n.slice(0,2),16)+','+parseInt(n.slice(2,4),16)+','+parseInt(n.slice(4,6),16)+','+a+')';}
  root.style.setProperty('--sx',acc);
  root.style.setProperty('--sx-soft',soft(acc,.10));
  root.style.setProperty('--sx-40',soft(acc,.45));

  var list=document.getElementById('resList')||document.querySelector('.rows');
  if(!list)return;
  var rows=[].slice.call(list.querySelectorAll('.row'));

  function kindOf(t){t=(t||'').toLowerCase();
    if(t.indexOf('syllabus')>-1)return'Syllabus';
    if(t.indexOf('sample paper')>-1)return'Sample papers';
    if(t.indexOf('solution')>-1)return'Solutions';
    if(t.indexOf('worksheet')>-1)return'Worksheets';
    return'More';}
  var counts={},order=['Solutions','Worksheets','Sample papers','Syllabus','More'];
  rows.forEach(function(r){
    var sub=r.querySelector('.m span');
    var k=kindOf(sub?sub.textContent:r.textContent);
    r.setAttribute('data-kind',k);
    counts[k]=(counts[k]||0)+1;
  });
  var kinds=order.filter(function(k){return counts[k];});

  /* hero */
  var hero=document.querySelector('.phero');
  if(hero){
    hero.classList.add('sx-hero');
    if(name){var mk=document.createElement('div');mk.className='sx-mark';mk.setAttribute('aria-hidden','true');mk.textContent=name.charAt(0).toUpperCase();hero.appendChild(mk);}
    var sub=hero.querySelector('.sub');
    if(sub){
      var stats=document.createElement('div');stats.className='sx-stats';
      var total=rows.length;
      var bits='<span class="sx-stat"><b>'+total+'</b>&nbsp;PDF'+(total===1?'':'s')+'</span><span class="sx-stat">Every one opens right here</span><span class="sx-stat">100% free</span>';
      stats.innerHTML=bits;sub.parentNode.insertBefore(stats,sub.nextSibling);
    }
  }

  /* chips */
  var chipBox=list.previousElementSibling;
  if(!chipBox||!chipBox.classList.contains('chiprow')){
    chipBox=document.querySelector('.chiprow')||(function(){var d=document.createElement('div');d.className='chiprow';list.parentNode.insertBefore(d,list);return d;})();
  }
  if(kinds.length>1){
    chipBox.innerHTML='';
    function mkChip(label,k,n){
      var b=document.createElement('button');b.type='button';b.className='chip';b.setAttribute('data-kind',k);
      b.innerHTML=label+' <span class="n">'+n+'</span>';b.setAttribute('aria-pressed','false');
      return b;
    }
    var all=mkChip('All','',rows.length);all.classList.add('on');all.setAttribute('aria-pressed','true');
    chipBox.appendChild(all);
    kinds.forEach(function(k){chipBox.appendChild(mkChip(k,k,counts[k]));});
    function apply(k){
      rows.forEach(function(r){var on=!k||r.getAttribute('data-kind')===k;r.classList.toggle('hidden',!on);if(on)r.classList.add('sx-in');});
      [].forEach.call(chipBox.children,function(c){var on=c.getAttribute('data-kind')===k;c.classList.toggle('on',on);c.setAttribute('aria-pressed',on?'true':'false');});
      [].forEach.call(sideLinks,function(a){var on=a.getAttribute('data-kind')===k;a.classList.toggle('on',on);});
    }
    [].forEach.call(chipBox.children,function(c){c.addEventListener('click',function(){apply(c.getAttribute('data-kind'));});});
    window.__sxApply=apply;
  }

  /* sidebar jump links */
  var side=document.querySelector('.side'),sideLinks=[];
  if(side){
    var keep=[].slice.call(side.querySelectorAll('a')).filter(function(a){return a.getAttribute('href')!=='#resList';});
    [].slice.call(side.querySelectorAll('a')).forEach(function(a){a.parentNode.removeChild(a);});
    function mkLink(label,k){var a=document.createElement('a');a.setAttribute('data-kind',k);a.href='#resList';a.textContent=label;return a;}
    var ls=[mkLink('Everything','')].concat(kinds.map(function(k){return mkLink(k,k);}));
    ls.forEach(function(a){side.appendChild(a);sideLinks.push(a);
      a.addEventListener('click',function(e){e.preventDefault();if(window.__sxApply)window.__sxApply(a.getAttribute('data-kind'));list.scrollIntoView({behavior:'smooth'});});});
    keep.forEach(function(a){side.appendChild(a);});
  }

  /* reveal */
  if('IntersectionObserver'in window&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches){
    list.classList.add('sx-pre');
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('sx-in');io.unobserve(en.target);}});},{threshold:.04});
    rows.forEach(function(r,i){r.style.transitionDelay=Math.min(i,14)*24+'ms';io.observe(r);});
  }

  /* progress + top */
  var bar=document.createElement('div');bar.className='sx-progress';document.body.appendChild(bar);
  var top=document.createElement('button');top.type='button';top.className='sx-top';top.setAttribute('aria-label','Back to top');
  top.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18"><path d="M12 5l7 7-1.4 1.4L13 8.8V20h-2V8.8l-4.6 4.6L5 12z" fill="currentColor"/></svg>';
  top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
  document.body.appendChild(top);
  var tick=false;
  function upd(){
    tick=false;var h=document.documentElement;
    var p=h.scrollTop/((h.scrollHeight-h.clientHeight)||1);
    bar.style.width=(p*100).toFixed(2)+'%';
    top.classList.toggle('show',h.scrollTop>700);
  }
  window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});
  upd();
})();
