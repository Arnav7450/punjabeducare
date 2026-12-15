# -*- coding: utf-8 -*-
import os, json
SITE="/workspace/pe/site"; os.chdir(SITE)
ORIG="https://www.punjabeducare.org"

NAV=[("Home","index.html","home"),("E-Books","e-books.html","ebooks"),("Syllabus","syllabus.html","syllabus"),
     ("Students","students.html","students"),("Teachers","teachers.html","teachers")]

ICONS=dict(book='<path d="M4 5c3-1.6 6-1.6 8 0 2-1.6 5-1.6 8 0v13c-3-1.6-6-1.6-8 0-2-1.6-5-1.6-8 0V5z" fill="currentColor" opacity=".9"/><rect x="2" y="2" width="20" height="2.4" rx="1.2" fill="currentColor"/>',
cal='<rect x="3" y="4" width="18" height="17" rx="3.5" fill="currentColor"/><rect x="7" y="1.5" width="2.6" height="5" rx="1.3" fill="currentColor"/><rect x="14.4" y="1.5" width="2.6" height="5" rx="1.3" fill="currentColor"/><rect x="6" y="10" width="12" height="7.5" rx="1.5" fill="#fff" opacity=".85"/>',
notes='<path d="M4 4h16v3.2H4zM4 10h16v3.2H4zM4 16h9v3.2H4z" fill="currentColor"/>',
bulb='<path d="M12 3a6 6 0 0 0-3.5 10.9c.7.5 1 1.3 1 2.1h5c0-.8.3-1.6 1-2.1A6 6 0 0 0 12 3zM9.5 18h5v1.2a2.5 2.5 0 0 1-5 0V18z" fill="currentColor"/>',
target='<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="12" cy="12" r="3.4" fill="currentColor"/>',
compass='<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.8 8.2 13 13l-4.8 2.8L11 11z" fill="currentColor"/>',
ruler='<path d="M3 20 21 4v16H3z" fill="currentColor"/>',
flask='<path d="M10 3h4v5l4.5 9A3 3 0 0 1 15.8 21H8.2a3 3 0 0 1-2.7-4L10 8V3z" fill="currentColor"/>',
pin='<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z" fill="currentColor"/>',
spark='<path d="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z" fill="currentColor"/>',
play='<path d="M8 5v14l11-7z" fill="currentColor"/>')
def svg(k,s=22): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}">{ICONS[k]}</svg>'

def header(active):
    parts=[]
    for label,href,key in NAV:
        cls=' class="on"' if key==active else ''
        parts.append(f'<a href="{href}"{cls}>{label}</a>')
    nav="".join(parts)+'<a href="more.html">More</a>'
    return f'''<div class="strip"><div class="wrap">
  <div><span class="dot"></span><b data-en="Today's slides" data-pa="ਅੱਜ ਦੀਆਂ ਸਲਾਈਡਜ਼">Today's slides</b> <span data-en="for 6th to 10th are live" data-pa="6ਵੀਂ ਤੋਂ 10ਵੀਂ ਲਈ ਲਾਈਵ ਹਨ">for 6th to 10th are live</span></div>
  <div class="lang" id="langToggle"><span>ਪੰਜਾਬੀ</span><span>English</span></div>
</div></div>
<div class="hdr"><div class="wrap">
  <a class="logo" href="index.html"><span class="mark"><svg width="26" height="26" viewBox="0 0 24 24" fill="none"><path d="M3 6.5C6 4.8 9.5 4.8 12 6.5v12c-2.5-1.7-6-1.7-9 0v-12Z" fill="#fff" opacity=".95"/><path d="M21 6.5c-3-1.7-6.5-1.7-9 0v12c2.5-1.7 6-1.7 9 0v-12Z" fill="#fff" opacity=".75"/></svg></span><span><span class="nm">Punjab<i>Educare</i></span><span class="sub" style="display:block">Free study material · PSEB</span></span></a>
  <nav class="main">{nav}</nav>
  <div class="search" data-search><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span class="stxt">Search book, subject, paper…</span><kbd>⌘K</kbd></div>
  <button class="iconbtn" id="themeBtn" title="Theme"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
  <a class="cta" href="https://play.google.com/store/apps/details?id=com.deepakkumar.PunjabEducare" target="_blank" rel="noopener">Get the app</a>
  <button class="iconbtn burger" id="burger"><svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></div>
<div class="drawer" id="drawer">
  <div style="font-family:Sora;font-weight:800;font-size:19px;margin-bottom:14px">PunjabEducare</div>
  {''.join(f'<a href="{h}">{l}</a>' for l,h,_ in NAV)}
  <a href="more.html">More</a><a href="faq.html">FAQ</a><a href="contact.html">Contact</a>
</div>
<div class="scrim" id="scrim"></div>'''

SEARCH_MODAL='''<div class="modal" id="searchModal"><div class="mbox">
  <input id="mInput" placeholder="Search classes, subjects, books, pages…"/>
  <div class="mres" id="mRes"></div>
  <div class="mfoot"><span>↵ to open</span><span>esc to close</span><span style="margin-left:auto">PunjabEducare search</span></div>
</div></div>'''

def footer():
    return '''<div class="ftr"><div class="wrap">
  <div class="who">
    <b>PunjabEducare</b>
    A free study companion for Punjab School Education Board students, run by teachers. Built and maintained by Deepak Kumar, Math Master, GSSS Nurpur, Jalandhar.
    <a class="gp" href="https://play.google.com/store/apps/details?id=com.deepakkumar.PunjabEducare" target="_blank" rel="noopener">''' + svg('play',14) + ''' Get it on Google Play</a>
  </div>
  <div><h4>Students</h4><a href="e-books.html">E-Books</a><a href="todays-slides.html">Today's Slides</a><a href="date-sheet.html">Date Sheet</a><a href="nmms.html">NMMS / NTSE</a></div>
  <div><h4>Teachers</h4><a href="teachers.html">Teachers' Station</a><a href="lep.html">LEP Material</a><a href="learning-outcomes.html">Learning Outcomes</a></div>
  <div><h4>Site</h4><a href="about.html">About</a><a href="contact.html">Contact</a><a href="faq.html">FAQ</a><a href="report.html">Report a correction</a></div>
</div></div>
<div class="wm">concept · punjabeducare redesign</div>
''' + SEARCH_MODAL + '<script src="assets/js/index_data.js"></script><script src="assets/js/main.js"></script></body></html>'

def page(title, active, body, desc=""):
    return f'''<!DOCTYPE html><html lang="pa"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc or title}">
<title>{title}</title>
<link rel="stylesheet" href="assets/css/site.css"></head><body>
{header(active)}
<main>{body}</main>
{footer()}'''

P={}
def add(name,title,active,body,desc=""):
    P[name]=page(title,active,body,desc)

TILE='<a class="tile" href="{u}"><div class="n">{n}</div><div class="pn">{pn}</div><div class="en">{en}</div><span class="arw">→</span></a>'
def tiles_html():
    t=""
    for i in range(1,6): t+=TILE.format(u=f"class-{i}.html",n=i,pn="ਪ੍ਰਾਇਮਰੀ",en="Primary")
    for i in range(6,9): t+=TILE.format(u=f"class-{i}.html",n=i,pn="ਮਿਡਲ",en="Middle")
    t+=TILE.format(u="class-9.html",n=9,pn="ਸੈਕੰਡਰੀ",en="Secondary").replace('class="tile"','class="tile mid"')
    t+=TILE.format(u="class-10.html",n=10,pn="ਸੈਕੰਡਰੀ",en="Board year").replace('class="tile"','class="tile hot"')
    t+=TILE.format(u="stream-11.html",n=11,pn="ਸੀਨੀਅਰ ਸੈਕੰਡਰੀ",en="Science · Com. · Hum.")
    t+=TILE.format(u="stream-12.html",n=12,pn="ਸੀਨੀਅਰ ਸੈਕੰਡਰੀ",en="Science · Com. · Hum.")
    return t

home_body=f'''
<div class="hero"><div class="wrap">
  <div>
    <span class="eyebrow">{svg('spark',13)} <b>100% free</b> · PSEB syllabus · Punjabi medium first</span>
    <h1 data-en="Every book, slide and paper, sorted by your class." data-pa="ਹਰ ਕਿਤਾਬ, ਸਲਾਈਡ ਅਤੇ ਪੇਪਰ, ਤੁਹਾਡੀ ਕਲਾਸ ਦੇ ਹਿਸਾਬ ਨਾਲ।" style="margin-top:22px">Every book, slide and paper, sorted <em>by your class.</em></h1>
    <div class="sub">No more hunting through link lists. Pick your class once, get its books, daily slides, notes, date sheet and papers on one clean page.
      <span class="pn">ਤੁਹਾਡੀ ਕਲਾਸ ਦੀ ਸਾਰੀ ਸਮੱਗਰੀ, ਇੱਕ ਸਾਫ਼ ਪੰਨੇ ਤੇ।</span></div>
    <div class="btnrow"><a class="btn p" href="students.html">Pick your class ↓</a><a class="btn s" href="e-books.html">Browse E-Books</a></div>
    <div class="facts"><div><b>1–12</b><span>All classes covered</span></div><div><b>Free</b><span>No login, no ads</span></div><div><b>2019</b><span>Serving since</span></div></div>
  </div>
  <div class="stage">
    <div class="flo a">{svg('book')} Textbook, chapter-wise</div>
    <div class="bigcard">
      <div class="hd"><div class="t">Class 9 · Today</div><span class="live">● Updated today</span></div>
      <div class="chiprow"><span class="chip on">Math</span><span class="chip">Science</span><span class="chip">English</span><span class="chip">Punjabi</span><span class="chip">SST</span><span class="chip">Hindi</span><span class="chip">Computer</span></div>
      <a class="slot" href="subject-9-math.html"><div class="ic" style="background:#FFF1E2">{svg('ruler')}</div><div class="m"><b>Math · Ch 9 — Revision slides</b><span>Today · 14 slides · 3.2 MB</span></div><div class="dl">Get ↓</div></a>
      <a class="slot" href="subject-9-science.html"><div class="ic" style="background:#E7F7EF;color:#16814F">{svg('flask')}</div><div class="m"><b>Science · Ch 6 — Notes + worksheet</b><span>Today · 2 files · 5.1 MB</span></div><div class="dl">Get ↓</div></a>
      <a class="slot" href="subject-9-english.html"><div class="ic" style="background:#EAF1FB;color:#2C5EA8">{svg('book')}</div><div class="m"><b>English · Reading comprehension</b><span>Yesterday · 1 file · 1.8 MB</span></div><div class="dl">Get ↓</div></a>
    </div>
    <div class="flo b">{svg('cal')} Date sheet · Nov &amp; Feb exams</div>
    <div class="bubble">{svg('pin',13)} <span data-en="Works offline once saved" data-pa="ਸੇਵ ਕਰਨ ਤੇ ਆਫਲਾਈਨ ਚੱਲਦਾ ਹੈ">Works offline once saved</span> · <b>no login, no ads</b></div>
  </div>
</div></div>

<div class="sec"><div class="wrap">
  <div class="shead"><div><h2 data-en="Pick your class" data-pa="ਆਪਣੀ ਕਲਾਸ ਚੁਣੋ">Pick your class</h2><p>One tap opens everything made for that class. <span class="pn">ਆਪਣੀ ਕਲਾਸ ਚੁਣੋ</span></p></div><a class="more" href="students.html">11th–12th streams →</a></div>
  <div class="tiles">{tiles_html()}</div>
</div></div>

<div class="sec"><div class="wrap">
  <div class="shead"><div><h2>Everything else, one tap away</h2><p>The tools students and teachers open the most.</p></div></div>
  <div class="res">
    <a class="rc" href="e-books.html"><div class="ic">{svg('book')}</div><b>E-Books</b><span>PSEB textbooks, 1st to 12th, chapter-wise</span></a>
    <a class="rc" href="todays-slides.html"><div class="ic">{svg('cal')}</div><b>Today's Slides</b><span>Daily classroom slides, fresh every morning</span></a>
    <a class="rc" href="date-sheet.html"><div class="ic">{svg('notes')}</div><b>Date Sheet</b><span>Exam schedules for every grade</span></a>
    <a class="rc" href="gk-booster.html"><div class="ic">{svg('bulb')}</div><b>GK Booster</b><span>Daily general knowledge practice</span></a>
    <a class="rc" href="nmms.html"><div class="ic">{svg('target')}</div><b>NMMS · NTSE</b><span>Scholarship exam prep material</span></a>
    <a class="rc" href="syllabus.html"><div class="ic">{svg('compass')}</div><b>Syllabus</b><span>Full PSEB syllabus, every subject</span></a>
  </div>
  <div class="progs">
    <a class="hl" href="school-of-eminence.html">Schools of Eminence</a><a href="business-blaster.html">Business Blaster</a><a href="mission-samarth.html">Mission Samarth</a><a href="uddan.html">Uddan</a><a href="mashaal.html">Mashaal</a><a href="azad-sabad.html">Azad Sabad</a><a href="smart-schools.html">Smart Schools</a><a href="learning-outcomes.html">Learning Outcomes</a><a href="competency-plan.html">Competency Plan</a>
  </div>
</div></div>

<div class="sec"><div class="wrap">
  <div class="band">
    <div class="tx"><h3>Teachers' Station</h3><p>Lesson plans, master slides, worksheets and training material, arranged by wing and subject. Built for the classroom, not just the screen.</p>
    <div class="badges"><span>Primary</span><span>Secondary</span><span>Senior Secondary</span><span>LEP material</span></div></div>
    <a class="btn" href="teachers.html">Open Teachers' Station →</a>
  </div>
</div></div>'''
add("index.html","Punjab Educare — free PSEB study material for every class","home",home_body,
    "Free PSEB textbooks, daily slides, syllabus, date sheets and exam material for Punjab School Education Board students, class 1 to 12.")

# ---------- E-BOOKS ----------
def dgrid(cards,icon="book"):
    out=""
    for t,s,u,note in cards:
        out+=f'''<a class="dcard" href="{u}"><div class="top"><span class="ic">{svg(icon)}</span><span><b>{t}</b><span>{s}</span></span></div><div class="ft"><span>{note}</span><span class="dl">Open ↓</span></div></a>'''
    return f'<div class="dgrid">{out}</div>'

eb=f'''<div class="phero"><div class="wrap">
  <div class="crumb"><a href="index.html">Home</a> / E-Books</div>
  <h1>E-Books</h1>
  <p class="sub">Every PSEB textbook, free to download and keep on your device. <span class="pn">ਆਪਣੀ ਵਰਤੋਂ ਲਈ ਪਾਠ ਪੁਸਤਕ ਡਾਉਨਲੋਡ ਕਰੋ ਅਤੇ ਆਪਣੀ ਡਿਵਾਈਸ ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਕਰੋ।</span></p>
  <div class="notice"><b>Fair use notice (from PSEB):</b> textbooks are for teachers, students and parents only. Misuse such as printing them for sale is a legal offence. — Chairman, Punjab School Education Board</div>
</div></div></div>
<div class="sec"><div class="wrap">
  <div class="shead"><div><h2>Choose your wing</h2><p>Textbooks grouped the way PSEB splits them.</p></div></div>
  {dgrid([("1st to 5th","Primary wing textbooks","e-books-1-5.html","5 subjects"),
          ("6th to 10th","Middle &amp; secondary textbooks","e-books-6-10.html","8 subjects"),
          ("11th &amp; 12th","Senior secondary, all streams","e-books-11-12.html","3 streams")])}
</div></div>'''
add("e-books.html","E-Books — Punjab Educare","ebooks",eb)

def eblist(t,items):
    rows="".join(f'<a class="row" href="{ORIG}/e-books" target="_blank" rel="noopener"><span class="ic">{svg("book")}</span><span class="m"><b>{n}</b><span>{d}</span></span><span class="go">Download ↓</span></a>' for n,d in items)
    return f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="e-books.html">E-Books</a> / {t}</div>
  <h1>{t}</h1><p class="sub">Download and save on your device for your use. Each book opens from the PSEB library, so links never go stale.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="rows">{rows}</div></div></div>'''
add("e-books-1-5.html","E-Books · 1st to 5th — Punjab Educare","ebooks",eblist("1st to 5th",[("Punjabi · ਪੰਜਾਬੀ","All five classes, PSEB edition"),("English","All five classes, PSEB edition"),("Math","All five classes, PSEB edition"),("Hindi","All five classes, PSEB edition"),("Welcome Life","Health &amp; life skills, PSEB edition")]))
add("e-books-6-10.html","E-Books · 6th to 10th — Punjab Educare","ebooks",eblist("6th to 10th",[("Punjabi · ਪੰਜਾਬੀ","Classes 6–10, PSEB edition"),("English","Classes 6–10, PSEB edition"),("Math","Classes 6–10, PSEB edition"),("Science","Classes 6–10, PSEB edition"),("Social Science","Classes 6–10, PSEB edition"),("Hindi","Classes 6–10, PSEB edition"),("Computer Science","Classes 6–10, PSEB edition"),("Welcome Life","Classes 9 &amp; 10, PSEB edition")]))
add("e-books-11-12.html","E-Books · 11th & 12th — Punjab Educare","ebooks",eblist("11th & 12th",[("Science stream","Physics, Chemistry, Biology, Math + electives"),("Commerce stream","Accounts, Business Studies, Economics + electives"),("Humanities stream","History, Political Science, Geography + electives"),("Punjabi &amp; English","Compulsory subjects, both classes")]))

with open("pages.pkl.tmp","w") as f: f.write("ok")
import pickle
pickle.dump(P,open("pages1.pkl","wb"))
print("batch1:",len(P))

# ---------- STUDENTS ----------
st=f'''<div class="phero"><div class="wrap">
  <div class="crumb"><a href="index.html">Home</a> / Students</div>
  <h1>Students' Corner</h1>
  <p class="sub">Pick your wing, then your class. Everything else is already sorted for you. <span class="pn">ਆਪਣਾ ਵਿੰਗ ਚੁਣੋ, ਫਿਰ ਆਪਣੀ ਕਲਾਸ।</span></p>
</div></div></div>
<div class="sec"><div class="wrap">
  {dgrid([("Primary","Classes 1 to 5","students-primary.html","ਪ੍ਰਾਇਮਰੀ"),
          ("Secondary","Classes 6 to 10","class-9.html","ਸੈਕੰਡਰੀ"),
          ("Senior Secondary","Classes 11 & 12, all streams","stream-11.html","ਸੀਨੀਅਰ ਸੈਕੰਡਰੀ"),
          ("LEP Material","Foundational bridging material","lep.html","Punjab educare")],icon="compass")}
</div></div>
<div class="sec"><div class="wrap">
  <div class="shead"><div><h2>Or jump straight to your class</h2><p>Every class page carries its books, slides and exam material.</p></div></div>
  <div class="tiles">{tiles_html()}</div>
</div></div>'''
add("students.html","Students' Corner — Punjab Educare","students",st)
add("students-primary.html","Primary Wing — Punjab Educare","students",f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="students.html">Students</a> / Primary</div>
<h1>Primary · ਪ੍ਰਾਇਮਰੀ</h1><p class="sub">Classes 1 to 5. Playful layout, big buttons, the same serious content.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="tiles">{"".join(TILE.format(u=f"class-{i}.html",n=i,pn="ਪ੍ਰਾਇਮਰੀ",en="Primary") for i in range(1,6))}</div></div></div>''')

# ---------- CLASS PAGES ----------
SUBJ9=[("Punjabi · ਪੰਜਾਬੀ","/9th-punjabi"),("English","/9th-english"),("Math","/9th-math"),("Science","/9th-science"),("Social Science","/9th-social-science"),("Hindi","/9th-hindi"),("Computer Science","/9th-computer-science"),("Welcome Life","/9th-welcome-life"),("Physical Education","/phy-edu-main/9th-phy-edu")]
SUBJ67=[("Punjabi · ਪੰਜਾਬੀ",None),("English",None),("Math",None),("Science",None),("Social Science",None),("Hindi",None),("Computer Science",None)]
SUBJ10=[("Punjabi · ਪੰਜਾਬੀ",None),("English",None),("Math",None),("Science",None),("Social Science",None),("Hindi",None),("Computer Science",None),("Welcome Life",None)]
SUBJ15=[("Punjabi · ਪੰਜਾਬੀ",None),("English",None),("Math",None),("Hindi",None),("Welcome Life",None)]

def class_page(n,pn,en,subjects,orig_path):
    rows=""
    for name,sub in subjects:
        link=f"{ORIG}{sub}" if sub else f"{ORIG}{orig_path}"
        label="Open subject ↓" if sub else "Open material ↓"
        rows+=f'<a class="row" href="{link}" target="_blank" rel="noopener"><span class="ic">{svg("book")}</span><span class="m"><b>{name}</b><span>Textbook, slides, notes and exercises</span></span><span class="go">{label}</span></a>'
    side=f'''<div class="side"><h4>Quick links</h4>
      <a href="e-books.html">{svg('book')} E-Books</a><a href="todays-slides.html">{svg('cal')} Today's Slides</a><a href="date-sheet.html">{svg('notes')} Date Sheet</a><a href="syllabus.html">{svg('compass')} Syllabus</a><a href="gk-booster.html">{svg('bulb')} GK Booster</a></div>'''
    return f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="students.html">Students</a> / Class {n}</div>
  <h1>Class {n} <span class="pn" style="font-size:26px;color:var(--pn-gold)">· {pn}</span></h1>
  <p class="sub">Everything for class {n}, on one page: {en}.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="split"><div>{side}</div>
<div><div class="rows">{rows}</div>
<div class="dgrid" style="margin-top:22px">
<a class="dcard" href="todays-slides.html"><div class="top"><span class="ic">{svg('cal')}</span><span><b>Today's slides</b><span>Fresh every morning</span></span></div><div class="ft"><span>Daily</span><span class="dl">Open ↓</span></div></a>
<a class="dcard" href="date-sheet.html"><div class="top"><span class="ic">{svg('notes')}</span><span><b>Date sheet</b><span>Nov &amp; Feb exams</span></span></div><div class="ft"><span>Updated</span><span class="dl">Open ↓</span></div></a>
<a class="dcard" href="{ORIG}{orig_path}" target="_blank" rel="noopener"><div class="top"><span class="ic">{svg('compass')}</span><span><b>Full class library</b><span>Every file for class {n}</span></span></div><div class="ft"><span>Original site</span><span class="dl">Open ↓</span></div></a>
</div></div></div></div></div>'''

for i in range(1,6): add(f"class-{i}.html",f"Class {i} — Punjab Educare","students",class_page(i,"ਪ੍ਰਾਇਮਰੀ","Primary",SUBJ15,"/primary-main-students"))
for i in range(6,9): add(f"class-{i}.html",f"Class {i} — Punjab Educare","students",class_page(i,"ਮਿਡਲ","Middle",SUBJ67,f"/main-{i}th-class"))
add("class-9.html","Class 9 — Punjab Educare","students",class_page(9,"ਸੈਕੰਡਰੀ","Secondary",SUBJ9,"/main-9th-class"))
add("class-10.html","Class 10 — Punjab Educare","students",class_page(10,"ਸੈਕੰਡਰੀ","Secondary · board year",SUBJ10,"/main-10th-class"))

# ---------- STREAMS ----------
def stream_page(n):
    cards=""
    for nm,pn_,desc,slug in [("Science","ਸਾਇੰਸ","Physics, Chemistry, Biology/Biotech, Math + electives","science"),("Commerce","ਕਾਮਰਸ","Accounts, Business Studies, Economics + electives","commerce"),("Humanities","ਹਿਊਮੇਨਿਟੀਜ਼","History, Political Science, Geography, Punjabi + electives","humanities")]:
        g="10-1" if n==11 else "10-2"
        cards+=f'''<a class="stream" href="{ORIG}/{n}th-{slug}-group-{g}" target="_blank" rel="noopener"><div class="ic" style="background:linear-gradient(135deg,#FF7A1A,#FFB01F)">{n}</div><b>{nm} · {pn_}</b><span>{desc}</span></a>'''
    return f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="students.html">Students</a> / Class {n}</div>
  <h1>Class {n} <span class="pn" style="font-size:26px;color:var(--pn-gold)">· ਸੀਨੀਅਰ ਸੈਕੰਡਰੀ</span></h1>
  <p class="sub">Pick your stream. Its full library opens with one tap.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="streams">{cards}</div></div></div>'''
add("stream-11.html","Class 11 streams — Punjab Educare","students",stream_page(11))
add("stream-12.html","Class 12 streams — Punjab Educare","students",stream_page(12))

# ---------- SUBJECT PAGES ----------
def subject_page(cls,subj,icon,orig_sub):
    rows=f'''
<a class="row" href="{ORIG}{orig_sub}" target="_blank" rel="noopener"><span class="ic">{svg('book')}</span><span class="m"><b>Full textbook · ਪੂਰੀ ਕਿਤਾਬ</b><span>PSEB edition, chapter-wise PDFs</span></span><span class="go">Open ↓</span></a>
<a class="row" href="todays-slides.html"><span class="ic">{svg('cal')}</span><span class="m"><b>Today's slides</b><span>Classroom slides for {subj}, fresh daily</span></span><span class="go">Open ↓</span></a>
<a class="row" href="{ORIG}{orig_sub}" target="_blank" rel="noopener"><span class="ic">{svg('notes')}</span><span class="m"><b>Notes &amp; exercises</b><span>Chapter notes, worksheets, solutions</span></span><span class="go">Open ↓</span></a>
<a class="row" href="{ORIG}{orig_sub}" target="_blank" rel="noopener"><span class="ic">{svg('target')}</span><span class="m"><b>Question bank &amp; papers</b><span>Practice sets and previous papers</span></span><span class="go">Open ↓</span></a>
<a class="row" href="syllabus.html"><span class="ic">{svg('compass')}</span><span class="m"><b>Syllabus</b><span>What's in the exam, chapter by chapter</span></span><span class="go">Open ↓</span></a>'''
    return f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="class-{cls}.html">Class {cls}</a> / {subj}</div>
  <h1>{subj} <span class="pn" style="font-size:26px;color:var(--pn-gold)">· Class {cls}</span></h1>
  <p class="sub">One subject, every resource it has.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="split">
<div class="side"><h4>Jump to</h4><a class="on" href="#">Textbook</a><a href="#">Slides</a><a href="#">Notes</a><a href="#">Papers</a><a href="syllabus.html">Syllabus</a></div>
<div><div class="chiprow"><span class="chip on">Textbook</span><span class="chip">Slides</span><span class="chip">Notes</span><span class="chip">Papers</span></div><div class="rows">{rows}</div></div>
</div></div></div>'''
add("subject-9-math.html","Math · Class 9 — Punjab Educare","students",subject_page(9,"Math","ruler","/9th-math"))
add("subject-9-science.html","Science · Class 9 — Punjab Educare","students",subject_page(9,"Science","flask","/9th-science"))
add("subject-9-english.html","English · Class 9 — Punjab Educare","students",subject_page(9,"English","book","/9th-english"))

# ---------- TEACHERS ----------
def teachers_page(title,wings,desc):
    g=dgrid([(w[0],w[1],w[2],w[3]) for w in wings],icon="compass")
    return f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Teachers</div>
  <h1>{title}</h1><p class="sub">{desc}</p></div></div></div>
<div class="sec"><div class="wrap">{g}</div></div>'''
add("teachers.html","Teachers' Station — Punjab Educare","teachers",teachers_page("Teachers' Station",
 [("Primary","Lesson plans &amp; slides, classes 1–5","teachers-primary.html","ਪ੍ਰਾਇਮਰੀ"),
  ("Secondary","Master slides &amp; worksheets, 6–10","teachers-secondary.html","ਸੈਕੰਡਰੀ"),
  ("Senior Secondary","Stream-wise teaching material, 11–12","teachers-senior.html","ਸੀਨੀਅਰ ਸੈਕੰਡਰੀ"),
  ("LEP Material","Foundational bridging material","lep.html","Punjab educare")],
 "Everything a PSEB teacher needs, arranged by wing and subject instead of one endless link list."))
add("teachers-primary.html","Teachers · Primary — Punjab Educare","teachers",teachers_page("Primary wing",
 [("Lesson plans","Classes 1–5, subject-wise",f"{ORIG}/primary-main-teachers","opens on the original site"),
  ("Master slides","Ready classroom decks",f"{ORIG}/primary-main-teachers","opens on the original site"),
  ("Worksheets","Print-ready practice",f"{ORIG}/primary-main-teachers","opens on the original site")],
 "Classes 1 to 5. Built for the classroom, not just the screen."))
add("teachers-secondary.html","Teachers · Secondary — Punjab Educare","teachers",teachers_page("Secondary wing",
 [("Lesson plans","Classes 6–10, subject-wise",f"{ORIG}/teachers-corner-sec","opens on the original site"),
  ("Master slides","Ready classroom decks",f"{ORIG}/teachers-corner-sec","opens on the original site"),
  ("Worksheets","Print-ready practice",f"{ORIG}/teachers-corner-sec","opens on the original site")],
 "Classes 6 to 10. Everything arranged by subject first."))
add("teachers-senior.html","Teachers · Senior Secondary — Punjab Educare","teachers",teachers_page("Senior Secondary wing",
 [("Lesson plans","Classes 11–12, stream-wise",f"{ORIG}/senior-secondary-teacher-main","opens on the original site"),
  ("Master slides","Ready classroom decks",f"{ORIG}/senior-secondary-teacher-main","opens on the original site"),
  ("Worksheets","Print-ready practice",f"{ORIG}/senior-secondary-teacher-main","opens on the original site")],
 "Classes 11 and 12 across Science, Commerce and Humanities."))
add("lep.html","LEP Study Material — Punjab Educare","teachers",f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / LEP</div>
  <h1>LEP Study Material</h1><p class="sub">Foundational bridging material for the Learning Enhancement Programme, for students and teachers alike.</p></div></div></div>
<div class="sec"><div class="wrap"><a class="btn p" href="{ORIG}/lep" target="_blank" rel="noopener">Open the LEP library →</a></div></div>''')

import pickle
pickle.dump(P,open("pages2.pkl","wb"))
print("batch2:",len(P))

# ---------- SYLLABUS ----------
rows=""
for n in list(range(1,13)):
    pn="ਪ੍ਰਾਇਮਰੀ" if n<6 else ("ਮਿਡਲ" if n<9 else ("ਸੈਕੰਡਰੀ" if n<11 else "ਸੀਨੀਅਰ ਸੈਕੰਡਰੀ"))
    href=f"class-{n}.html" if n<11 else f"stream-{n}.html"
    rows+=f'<tr><td>Class {n}</td><td class="pn">{pn}</td><td><a href="{ORIG}/pseb-syllabus" target="_blank" rel="noopener">Open official syllabus ↓</a></td><td><a href="{href}">See class page →</a></td></tr>'
sy=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Syllabus</div>
  <h1>PSEB Syllabus</h1><p class="sub">The official syllabus for every class, in one table. <span class="pn">ਹਰ ਕਲਾਸ ਦਾ ਅਧਿਕਾਰਤ ਸਿਲੇਬਸ।</span></p></div></div></div>
<div class="sec"><div class="wrap"><div class="tblwrap"><table class="tbl">
<tr><th>Class</th><th>Wing</th><th>Official syllabus</th><th>Redesigned class page</th></tr>{rows}
</table></div></div></div>'''
add("syllabus.html","PSEB Syllabus — Punjab Educare","syllabus",sy)

# ---------- PROGRAMS ----------
PROGS=[
 ("todays-slides","Today's Slides","ਅੱਜ ਦੀਆਂ ਸਲਾਈਡਜ਼","The day's classroom slides for classes 6 to 10, posted fresh every morning so students never miss a lesson.","cal",["Morning drop, subject by subject","Matches the PSEB teaching pace","Saves as PDF for offline revision"]),
 ("gk-booster","GK Booster","ਜੀ.ਕੇ. ਬੂਸਟਰ","Daily general-knowledge practice that compounds: a little every day beats a cram before the exam.","bulb",["Daily question sets","Punjab, India and world coverage","Built for competitive exam prep"]),
 ("competition-and-exams","Competition & Exams","ਮੁਕਾਬਲੇ ਅਤੇ ਪ੍ਰੀਖਿਆਵਾਂ","Preparation material for the competitive exams PSEB students face, in one place instead of scattered posts.","target",["Past papers and patterns","Practice sets","Notifications and dates"]),
 ("uddan","Uddan","ਉੱਡਣ","Flight programme material for students aiming higher, collected and organised.","spark",["Programme material","Practice resources","Teacher support files"]),
 ("nmms","NMMS","ਐੱਨ.ਐੱਮ.ਐੱਮ.ਐੱਸ.","National Means-cum-Merit Scholarship prep: past papers, model sets and study notes for the qualifying exam.","target",["Model test papers","MAT & SAT sections","Class 8 focus"]),
 ("ntse","NTSE","ਐੱਨ.ਟੀ.ਐੱਸ.ਈ.","National Talent Search Examination material: stage-wise notes, MAT practice and past papers.","target",["MAT practice","SAT notes","Stage 1 & 2 material"]),
 ("mashaal","Mashaal","ਮਸ਼ਾਲ","The Mashaal programme's reading and learning material, kept in order and easy to open.","bulb",["Programme reading","Activity material","Teacher guidance"]),
 ("azad-sabad","Azad Sabad","ਅਜ਼ਾਦ ਸਬਦ","Vocabulary and word-power building for Punjabi medium learners, one word at a time.","book",["Daily word drops","Meaning + usage","Punjabi & English pairs"]),
 ("smart-schools","Smart Schools","ਸਮਾਰਟ ਸਕੂਲ","Material supporting Punjab's smart school initiative: digital lessons and classroom tech resources.","compass",["Digital lessons","Smart class resources","Teacher how-tos"]),
 ("school-of-eminence","Schools of Eminence","ਸਕੂਲ ਆਫ਼ ਐਮੀਨੈਂਸ","Material for the Schools of Eminence programme, arranged the way its classrooms actually use it.","spark",["Programme curriculum","Practice material","Assessment support"]),
 ("business-blaster","Business Blaster","ਬਿਜ਼ਨਸ ਬਲਾਸਟਰ","Punjab's student entrepreneurship programme: idea workbooks, templates and case material.","bulb",["Idea workbooks","Pitch templates","Student case studies"]),
 ("mission-samarth","Mission Samarth","ਮਿਸ਼ਨ ਸਮਰੱਥ","Mission Samarth programme material, organised by stage so teachers find their level fast.","compass",["Stage-wise material","Training decks","Assessment tools"]),
 ("learning-outcomes","Learning Outcomes","ਲਰਨਿੰਗ ਆਉਟਕਮਜ਼","Class and subject wise learning outcomes, the reference teachers plan lessons against.","notes",["Class-wise outcomes","Subject-wise mapping","Assessment rubrics"]),
 ("competency-plan","Competency Enhancement Plan","ਕੰਪੀਟੈਂਸੀ ਪਲਾਨ","The competency enhancement plan's material and worksheets, kept current and in order.","notes",["Competency worksheets","Class-wise plans","Progress checks"]),
 ("naspas","NASPAS","ਨਾਸਪਾਸ","NASPAS programme material and practice sets for participating schools.","target",["Programme sets","Practice papers","Result tools"]),
 ("evaluation","Evaluation","ਮੁਲਾਂਕਣ","How PSEB evaluates: paper patterns, marking schemes and the official date sheets.","notes",["Paper patterns","Marking schemes","Date sheets"]),
]
def prog_page(t,pn,desc,icon,bullets,slug):
    b="".join(f'<div class="row"><span class="ic">{svg(icon)}</span><span class="m"><b>{x}</b></span></div>' for x in bullets)
    return f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="more.html">More</a> / {t}</div>
  <h1>{t} <span class="pn" style="font-size:24px;color:var(--pn-gold)">· {pn}</span></h1>
  <p class="sub">{desc}</p></div></div></div>
<div class="sec"><div class="wrap"><div class="split">
<div class="side"><h4>What's inside</h4>{b}</div>
<div><div class="rows">
<a class="row" href="{ORIG}/{slug if slug!='azad-sabad' else '%E0%A8%85%E0%A8%9C-%E0%A8%A6-%E0%A8%B8%E0%A8%AC%E0%A8%A6'}" target="_blank" rel="noopener"><span class="ic">{svg(icon)}</span><span class="m"><b>Open the full {t} library</b><span>On the original PunjabEducare site</span></span><span class="go">Open ↓</span></a>
<a class="row" href="{ORIG}/page-monitoring-team" target="_blank" rel="noopener"><span class="ic">{svg('pin')}</span><span class="m"><b>Found an error?</b><span>Contact the monitoring team directly</span></span><span class="go">Contact ↓</span></a>
</div></div></div></div></div>'''
for slug,t,pn,desc,icon,bullets in PROGS:
    add(f"{slug}.html",f"{t} — Punjab Educare","more",prog_page(t,pn,desc,icon,bullets,slug))

ds=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Date Sheet</div>
  <h1>Date Sheet</h1><p class="sub">Official PSEB exam schedules, the moment they release.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="rows">
<a class="row" href="{ORIG}/evaluation/date-sheet" target="_blank" rel="noopener"><span class="ic">{svg('notes')}</span><span class="m"><b>Open the current date sheet</b><span>On the original site, always the latest copy</span></span><span class="go">Open ↓</span></a>
<a class="row" href="evaluation.html"><span class="ic">{svg('cal')}</span><span class="m"><b>Paper patterns &amp; marking schemes</b><span>Know the exam before you sit it</span></span><span class="go">Open →</span></a>
</div></div></div>'''
add("date-sheet.html","Date Sheet — Punjab Educare","more",ds)

# ---------- MISC ----------
about=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / About</div>
  <h1>About PunjabEducare</h1>
  <p class="sub">A free study companion for Punjab School Education Board students, run by teachers. Built and maintained by Deepak Kumar, Math Master at GSSS Nurpur, Jalandhar.</p></div></div></div>
<div class="sec"><div class="wrap">
  <div class="res" style="grid-template-columns:repeat(3,1fr)">
    <div class="rc"><div class="ic">{svg('spark')}</div><b>Why it exists</b><span>To grow students' interest in learning, make syllabus revision easy, and add to their knowledge, through one free, open site.</span></div>
    <div class="rc"><div class="ic">{svg('pin')}</div><b>Found an error?</b><span>If anything posted here has a mistake, contact the team right away so it gets fixed for students' benefit.</span></div>
    <div class="rc"><div class="ic">{svg('play')}</div><b>Also on your phone</b><span>The same material as a PunjabEducare app on Google Play, made for low-data phones.</span></div>
  </div>
  <div class="band" style="background:linear-gradient(120deg,#13203B,#26355C)">
    <div class="tx"><h3>Meet the teacher behind it</h3><p>Deepak Kumar, Math Master, GSSS Nurpur, Jalandhar, maintains every page you see.</p></div>
    <a class="btn" href="deepak-kumar.html">Meet Deepak Kumar →</a>
  </div>
</div></div>'''
add("about.html","About — Punjab Educare","more",about)

contact=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Contact</div>
  <h1>Contact</h1><p class="sub">Questions, corrections or content suggestions. The monitoring team reads everything.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="contact">
  <div class="card">
    <div class="field"><label>Your name</label><input placeholder="e.g. Harpreet Singh"/></div>
    <div class="field"><label>Class / role</label><input placeholder="e.g. Class 9 student / teacher"/></div>
    <div class="field"><label>What is it about?</label><textarea placeholder="Page, subject and what's wrong or missing…"></textarea></div>
    <a class="btn p" href="{ORIG}/page-monitoring-team" target="_blank" rel="noopener">Send to the monitoring team →</a>
  </div>
  <div class="card"><h3 style="font-family:Sora;margin-bottom:14px">Faster routes</h3>
    <div class="rows" style="margin-top:0">
      <a class="row" href="{ORIG}/page-monitoring-team" target="_blank" rel="noopener"><span class="ic">{svg('pin')}</span><span class="m"><b>Monitoring team</b><span>Contact numbers on the original site</span></span><span class="go">Open ↓</span></a>
      <a class="row" href="report.html"><span class="ic">{svg('notes')}</span><span class="m"><b>Report a correction</b><span>Wrong answer, dead link, missing file</span></span><span class="go">Open →</span></a>
      <a class="row" href="faq.html"><span class="ic">{svg('bulb')}</span><span class="m"><b>FAQ</b><span>Most questions are answered there</span></span><span class="go">Open →</span></a>
    </div>
  </div>
</div></div></div>'''
add("contact.html","Contact — Punjab Educare","more",contact)

FAQS=[("Is PunjabEducare really free?","Yes. Every book, slide and paper on the site is free, with no login and no ads. It is maintained by teachers for PSEB students."),
("Which classes does it cover?","Class 1 to 12: primary, middle, secondary and all three senior-secondary streams (Science, Commerce, Humanities)."),
("Can I download the textbooks?","Yes. Download and save them on your device for personal study. Selling printed copies is a legal offence under the board's notice."),
("Is there an app?","Yes, PunjabEducare is on Google Play for Android phones, useful on low-data connections."),
("I found a mistake in the material. What do I do?","Contact the monitoring team from the Contact page. Corrections go up quickly once reported."),
("Is the material available in Punjabi?","Yes. The site is Punjabi-medium first, with English material alongside.")]
faq=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / FAQ</div>
  <h1>FAQ</h1><p class="sub">The questions students and parents ask the most.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQS)}</div></div></div>'''
add("faq.html","FAQ — Punjab Educare","more",faq)

report=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Report a correction</div>
  <h1>Report a correction</h1><p class="sub">A wrong answer, a dead link, a missing file. Tell the team and it gets fixed.</p></div></div></div>
<div class="sec"><div class="wrap"><div class="contact"><div class="card">
  <div class="field"><label>Which page or subject?</label><input placeholder="e.g. Class 9 Science, Chapter 6"/></div>
  <div class="field"><label>What's wrong?</label><textarea placeholder="Describe the mistake…"></textarea></div>
  <a class="btn p" href="{ORIG}/page-monitoring-team" target="_blank" rel="noopener">Send it in →</a>
</div><div class="card"><h3 style="font-family:Sora;margin-bottom:14px">Why it matters</h3>
<p style="color:var(--ink2);font-size:14px;line-height:1.65">The site's promise is simple: if anything posted here has an error, students should be able to get it fixed without hesitation. Every correction makes the next student's study cleaner.</p></div></div></div></div>'''
add("report.html","Report a correction — Punjab Educare","more",report)

media=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Media</div>
  <h1>Media Coverage</h1><p class="sub">Where PunjabEducare has appeared in the press.</p></div></div></div>
<div class="sec"><div class="wrap"><a class="btn p" href="{ORIG}/media-coverage-1" target="_blank" rel="noopener">See all coverage on the original site →</a></div></div>'''
add("media.html","Media Coverage — Punjab Educare","more",media)

dk=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / The person behind it</div>
  <h1>Deepak Kumar</h1>
  <p class="sub">Math Master at GSSS Nurpur, Jalandhar. Develops and maintains PunjabEducare, page by page, for Punjab's students.</p></div></div></div>
<div class="sec"><div class="wrap"><a class="btn p" href="{ORIG}/deepak-kumar" target="_blank" rel="noopener">Full profile on the original site →</a></div></div>'''
add("deepak-kumar.html","The person behind PunjabEducare","more",dk)

more_cards=[("Today's Slides","Daily classroom slides","todays-slides.html","6th–10th"),("GK Booster","Daily GK practice","gk-booster.html","daily"),("Competition & Exams","Competitive exam prep","competition-and-exams.html","prep"),("NMMS","Scholarship prep","nmms.html","class 8"),("NTSE","Talent search prep","ntse.html","stage 1 & 2"),("Uddan","Flight programme","uddan.html","programme"),("Mashaal","Reading programme","mashaal.html","programme"),("Azad Sabad","Word power","azad-sabad.html","daily"),("Smart Schools","Digital classrooms","smart-schools.html","programme"),("Schools of Eminence","Eminence programme","school-of-eminence.html","programme"),("Business Blaster","Student entrepreneurship","business-blaster.html","programme"),("Mission Samarth","Samarth programme","mission-samarth.html","programme"),("Learning Outcomes","Outcome mapping","learning-outcomes.html","reference"),("Competency Plan","Competency worksheets","competency-plan.html","worksheets"),("NASPAS","NASPAS material","naspas.html","programme"),("Evaluation","Patterns & schemes","evaluation.html","reference"),("Date Sheet","Exam schedules","date-sheet.html","official"),("Media Coverage","In the press","media.html","press"),("About","The project","about.html","since 2019"),("Contact","Talk to the team","contact.html","response fast"),("FAQ","Common questions","faq.html","answered"),("Report a correction","Fix an error","report.html","2 minutes")]
more=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / More</div>
  <h1>Everything on the site</h1><p class="sub">Every page, one grid. Nothing buried five clicks deep.</p></div></div></div>
<div class="sec"><div class="wrap">{dgrid([(t,s,u,note) for t,s,u,note in more_cards])}</div></div>'''
add("more.html","All pages — Punjab Educare","more",more)

p404=f'''<div class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a></div>
  <h1>Page not found</h1><p class="sub">That link doesn't exist here. The search or the class tiles will get you there faster.</p>
  <div class="btnrow" style="margin-top:24px"><a class="btn p" href="index.html">Back home</a><a class="btn s" href="more.html">All pages</a></div></div></div></div>'''
add("404.html","Page not found — Punjab Educare","more",p404)

# ---------- WRITE ----------
import pickle
pickle.dump(P,open("allpages.pkl","wb"))
for name,html_ in P.items():
    with open(name,"w") as f: f.write(html_)
print("TOTAL:",len(P))

# search index
IDX=[{"t":"Home","u":"index.html","k":"home start main punjab educare pseb"},
     {"t":"Students' Corner","u":"students.html","k":"students class wing corner"},
     {"t":"Teachers' Station","u":"teachers.html","k":"teachers station lesson plans master slides"},
     {"t":"E-Books","u":"e-books.html","k":"ebooks books textbook download pdf"},
     {"t":"PSEB Syllabus","u":"syllabus.html","k":"syllabus official"}]
for i in range(1,13):
    IDX.append({"t":f"Class {i}","u":f"class-{i}.html" if i<11 else f"stream-{i}.html","k":f"class {i} {i}ਵੀਂ ਕਲਾਸ subjects books"})
for slug,t,pn,desc,icon,bullets in PROGS:
    IDX.append({"t":t,"u":f"{slug}.html","k":f"{slug} {pn} programme {desc[:40]}"})
with open("assets/js/index_data.js","w") as f:
    f.write("window.PE_INDEX="+json.dumps(IDX,ensure_ascii=False)+";\n")
print("index entries:",len(IDX))
