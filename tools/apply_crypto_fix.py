import pathlib
p = pathlib.Path('web/index.html')
s = p.read_text(encoding='utf-8')
if 'function resetCrypto' not in s:
    old1 = """TOOLS.forEach(t=>{const run=async()=>{const i=$(t.id+'-i').value,o=$(t.id+'-o');if(!i){o.className='out';o.textContent='';return}try{o.className='out';o.textContent=await t.f(i,t.m?$(t.id+'-m').value:null,t.x?$(t.id+'-x').value:null)}catch(e){o.className='out err';o.textContent='⚠ '+(e.message||'Hata')}};
 ['-i','-m','-x'].forEach(s=>{const el=$(t.id+s);if(el)el.addEventListener('input',run)})});
"""
    new1 = old1 + """function resetCrypto(){if(!window.TOOLS)return;TOOLS.forEach(t=>{const i=$(t.id+'-i');if(i)i.value='';const o=$(t.id+'-o');if(o){o.className='out';o.textContent=''}const m=$(t.id+'-m');if(m)m.selectedIndex=0;const x=$(t.id+'-x');if(x)x.value=(t.x&&t.x.v!=null)?t.x.v:''})}
"""
    assert old1 in s, 'old1 not found'
    s = s.replace(old1, new1, 1)

    old2 = """function route(){clearInterval(Z.timer);const [a,b]=(location.hash.replace(/^#\/?/,'')||'home').split('/');
 if(STATIC.includes(a)&&!b){const v=showView(a);({menu:rMenu,mods:rMods,labs:rLabs,glossary:rg,checklist:rCk,progress:rProg,final:fr}[a]||(window.extRender&&window.extRender[a])||(()=>{}))();reveal(v);
  if(a==='terminal')setTimeout(()=>$('ti').focus(),60);else if(a!=='home'){const h=v.querySelector('h2');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}}return}
 const d=showView('dyn');
"""
    new2 = """function route(){clearInterval(Z.timer);const [a,b]=(location.hash.replace(/^#\/?/,'')||'home').split('/');
 const _prev=window._curView||null;
 if(STATIC.includes(a)&&!b){const v=showView(a);({menu:rMenu,mods:rMods,labs:rLabs,glossary:rg,checklist:rCk,progress:rProg,final:fr}[a]||(window.extRender&&window.extRender[a])||(()=>{}))();reveal(v);
  if(_prev==='crypto'&&a!=='crypto')resetCrypto();
  if(a==='crypto'&&_prev&&_prev!=='crypto')resetCrypto();
  window._curView=a;
  if(a==='terminal')setTimeout(()=>$('ti').focus(),60);else if(a!=='home'){const h=v.querySelector('h2');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}}return}
 const d=showView('dyn');
"""
    assert old2 in s, 'old2 not found'
    s = s.replace(old2, new2, 1)

    old3 = """ if(a==='mod'&&modById(b))rModule(b);else if(a==='lesson'&&lessonById(b))rLesson(b);else if(a==='quiz'&&modById(b))rQuizPage(b);else if(a==='lab'&&labById(b))rLab(b);else if(a==='exam')rExam();else if(window.extRoute&&window.extRoute(a,b)){}else{go('menu');return}
 reveal(d);const h=d.querySelector('h1,h2');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}}
"""
    new3 = """ if(a==='mod'&&modById(b))rModule(b);else if(a==='lesson'&&lessonById(b))rLesson(b);else if(a==='quiz'&&modById(b))rQuizPage(b);else if(a==='lab'&&labById(b))rLab(b);else if(a==='exam')rExam();else if(window.extRoute&&window.extRoute(a,b)){}else{go('menu');return}
 if(_prev==='crypto')resetCrypto();
 window._curView=a;
 reveal(d);const h=d.querySelector('h1,h2');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}}
"""
    assert old3 in s, 'old3 not found'
    s = s.replace(old3, new3, 1)

    p.write_text(s, encoding='utf-8')
    print('patched')
else:
    print('already patched')
