import io, sys

p = '/workspace/dashboard/build2.py'
s = open(p, encoding='utf-8').read()
orig = s


def rep(a, b, count=1):
    global s
    assert a in s, 'MISSING: ' + a[:120]
    s = s.replace(a, b, count)


CSS_ADD = r"""
/* v4: favorites, recent, copy, csv, ozmo */
.row .star{flex:0 0 auto}
.star{width:26px;height:26px;border:0;background:none;padding:0;cursor:pointer;color:#5D616B;display:grid;place-items:center;border-radius:8px;transition:color .15s,background .15s}
.star svg{width:15px;height:15px}
.star:hover{color:#D7AFC6;background:rgba(255,255,255,.05)}
.star.on{color:var(--plum)}
.star.on svg path{fill:currentColor;fill-opacity:.22}
.fcard .tx{padding-right:54px}
.fcard .fx{position:absolute;top:9px;right:9px;display:flex;gap:4px;opacity:0;transition:opacity .15s}
.fcard:hover .fx,.fcard:focus-within .fx{opacity:1}
.fcard .fx button{width:26px;height:26px;border-radius:8px;border:1px solid var(--line);background:rgba(12,9,12,.72);color:#9AA0AA;display:grid;place-items:center;cursor:pointer;padding:0}
.fcard .fx button:hover{color:#EDE7EC;border-color:var(--plum)}
.fcard .fx svg{width:14px;height:14px}
.btn.ghost{background:rgba(255,255,255,.04);border:1px solid var(--line);color:#D6D9E0;cursor:pointer;font:inherit;font-size:12.5px;padding:8px 13px;border-radius:99px}
.btn.ghost:hover{background:rgba(255,255,255,.09)}
.hintpad{padding:38px 2px;color:#6F737D;font-size:13px}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,18px);background:rgba(26,20,26,.96);border:1px solid var(--line);
  color:#EDE7EC;font-size:12.5px;padding:9px 16px;border-radius:99px;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:70}
#toast.show{opacity:1;transform:translate(-50%,0)}
.chat{display:flex;flex-direction:column;gap:12px;margin-top:22px}
.chatlog{display:flex;flex-direction:column;gap:10px;min-height:200px}
.bub{max-width:min(720px,88%);padding:11px 14px;border-radius:16px;font-size:13.5px;line-height:1.55;white-space:pre-wrap;word-break:break-word}
.bub.u{align-self:flex-end;background:linear-gradient(135deg,rgba(184,135,168,.92),rgba(184,135,168,.62));color:#1A1016;border-bottom-right-radius:6px}
.bub.a{align-self:flex-start;background:var(--card);border:1px solid var(--line);border-bottom-left-radius:6px}
.bub.e{align-self:flex-start;background:rgba(255,120,120,.08);border:1px solid rgba(255,120,120,.26);color:#FFB4B4}
.chatbar{display:flex;gap:8px;align-items:center;margin-top:4px}
.chatbar input{flex:1;background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--ink);font:inherit;font-size:13.5px;outline:none}
.chatbar input:focus{border-color:var(--plum)}
.chatcfg{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:8px;font-size:12px;color:#8B8F9A}
.chatcfg input{flex:1;max-width:300px;background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:10px;padding:9px 12px;color:var(--ink);font:inherit;font-size:12.5px;outline:none}
@media(max-width:720px){nav a span{display:none}nav a{justify-content:center;padding:10px 8px}}
"""

NAV_ADD = r"""      <a href="#/fav" data-tab="fav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 4.5 2.35 4.9 5.15.72-3.75 3.63.9 5.25L12 16.5l-4.65 2.5.9-5.25L4.5 10.1l5.15-.72L12 4.5Z"/></svg><span>Favorites</span></a>
      <a href="#/recent" data-tab="recent"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg><span>Recent</span></a>
      <a href="#/ozmo" data-tab="ozmo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 6.5A2 2 0 0 1 6.5 4.5h11a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-6l-4.5 3.5v-3.5h-.5a2 2 0 0 1-2-2v-7Z"/><path d="M9 8.5h6M9 11.5h4"/></svg><span>Ozmo</span></a>
"""

JS_ADD = r"""
/* ---------- v4: storage, index, favorites, recent, csv, ozmo ---------- */
const LS = {
  get: function(k, d){ try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch(e){ return d; } },
  set: function(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
};
const K_FAV='zeyad-favs', K_REC='zeyad-recent', K_OZ='zeyad-ozmo-chat', K_OZKEY='zeyad-ozmo-key';
const STARICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 4.5 2.35 4.9 5.15.72-3.75 3.63.9 5.25L12 16.5l-4.65 2.5.9-5.25L4.5 10.1l5.15-.72L12 4.5Z"/></svg>';
const LINKICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13.5a3.5 3.5 0 0 0 5 0l3-3a3.5 3.5 0 0 0-5-5l-1.2 1.2"/><path d="M14 10.5a3.5 3.5 0 0 0-5 0l-3 3a3.5 3.5 0 0 0 5 5l1.2-1.2"/></svg>';

const REG = {};
const SEARCH = [];
function buildIndex(){
  DATA.sections.forEach(function(sec){
    var seen = {};
    function walk(fid, trail){
      (sec.kids[fid]||[]).forEach(function(e){
        var path = trail.join(' / ');
        var rec = {sec:sec.id, id:e.i, n:e.n, m:e.m, f:!!e.f, path:path, d:e.d, s:e.s};
        REG[sec.id+'|'+e.i] = rec;
        SEARCH.push(rec);
        if(e.f && !seen[e.i]){ seen[e.i]=1; walk(e.i, trail.concat([e.n])); }
      });
    }
    (sec.roots||[]).forEach(function(r){ if(!seen[r]){ seen[r]=1; walk(r, []); } });
  });
}

function toast(msg){
  var el=document.getElementById('toast');
  if(!el){ el=document.createElement('div'); el.id='toast'; document.body.appendChild(el); }
  el.textContent=msg; el.classList.add('show');
  clearTimeout(el._t); el._t=setTimeout(function(){ el.classList.remove('show'); },1700);
}
function pageUrl(sec,id){ return location.origin+location.pathname+'#/'+sec+'/'+id; }
function copyText(t,msg){
  function done(){ toast(msg||'Copied'); }
  function fallback(){
    var ta=document.createElement('textarea'); ta.value=t; ta.style.position='fixed'; ta.style.top='-1000px';
    document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); }catch(e){}
    document.body.removeChild(ta); done();
  }
  if(navigator.clipboard && navigator.clipboard.writeText){
    navigator.clipboard.writeText(t).then(done, fallback);
  } else fallback();
}

function getFavs(){ return LS.get(K_FAV, []); }
function isFav(k){ return getFavs().some(function(f){ return f.k===k; }); }
function toggleFav(k){
  var list=getFavs(), i=-1;
  for(var j=0;j<list.length;j++){ if(list[j].k===k){ i=j; break; } }
  if(i>-1){ list.splice(i,1); LS.set(K_FAV,list); return false; }
  var r=REG[k]; if(!r) return false;
  list.unshift({k:k, sec:r.sec, id:r.id, n:r.n, m:r.m, f:r.f, path:r.path, t:Date.now()});
  LS.set(K_FAV, list); return true;
}
function starBtn(sec,id){
  var k=sec+'|'+id;
  return '<button class="star'+(isFav(k)?' on':'')+'" data-star="'+esc(k)+'" type="button" aria-label="Favorite" title="Favorite">'+STARICON+'</button>';
}
function applyStars(){
  view.querySelectorAll('[data-star]').forEach(function(b){ b.classList.toggle('on', isFav(b.dataset.star)); });
}
function pushRecent(sec,id){
  var r=REG[sec+'|'+id]; if(!r || r.f) return;
  var list=LS.get(K_REC,[]).filter(function(x){ return !(x.sec===sec && x.id===id); });
  list.unshift({sec:sec, id:id, n:r.n, m:r.m, path:r.path, t:Date.now()});
  LS.set(K_REC, list.slice(0,30));
}

function normSearch(str){
  var s=String(str==null?'':str).toLowerCase();
  s=s.replace(/[\u0660-\u0669]/g,function(d){ return String(d.charCodeAt(0)-0x0660); })
     .replace(/[\u06F0-\u06F9]/g,function(d){ return String(d.charCodeAt(0)-0x06F0); });
  s=s.replace(/[\u064B-\u0652\u0670\u0640\u06D6-\u06ED]/g,'');
  s=s.replace(/[\u0623\u0625\u0622\u0671]/g,'\u0627')
     .replace(/\u0649/g,'\u064A')
     .replace(/\u0629/g,'\u0647')
     .replace(/\u0624/g,'\u0648')
     .replace(/\u0626/g,'\u064A');
  return s.replace(/[^0-9a-z\u0600-\u06FF]+/g,' ').trim();
}

function csvCell(v){ var t=String(v==null?'':v); return /[",\r\n]/.test(t) ? '"'+t.replace(/"/g,'""')+'"' : t; }
function csvFor(secId, folderId){
  var sec=byId[secId], rows=[];
  function addFiles(list, path){
    list.forEach(function(e){ if(!e.f) rows.push([e.n, kind(e.m), e.d||'', e.s||'', path, 'https://drive.google.com/file/d/'+e.i+'/view']); });
  }
  if(folderId){
    addFiles(sec.kids[folderId]||[], crumbs(sec,folderId).map(function(c){ return c.name; }).join(' / '));
  } else {
    var seen={};
    (function walk(fid, path){
      var list=sec.kids[fid]||[];
      addFiles(list, path);
      list.forEach(function(e){ if(e.f && !seen[e.i]){ seen[e.i]=1; walk(e.i, (path?path+' / ':'')+e.n); } });
    });
    (sec.roots||[]).forEach(function(r){ if(!seen[r]){ seen[r]=1; walk(r, ''); } });
  }
  var head=['Name','Type','Modified','Size','Folder','Drive link'];
  return [head].concat(rows).map(function(r){ return r.map(csvCell).join(','); }).join('\r\n');
}
function downloadCsv(secId, folderId){
  var sec=byId[secId]; if(!sec) return;
  var label=sec.title + (folderId ? ' - ' + ((sec.folders[folderId]||{}).n||'') : '');
  var name=(label+'.csv').replace(/[\\/:*?"<>|]+/g,'-');
  var blob=new Blob(['\ufeff'+csvFor(secId,folderId)], {type:'text/csv;charset=utf-8'});
  var a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download=name;
  document.body.appendChild(a); a.click();
  setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 600);
  toast('CSV exported');
}

function renderFavs(){
  current={sec:null, folder:null};
  var list=getFavs();
  var rows=list.map(function(f){
    var k=kind(f.m), secTitle=(byId[f.sec]||{}).title||'';
    return '<div class="row" data-'+((f.f)?'folder':'open')+'="'+esc(f.id)+'" data-sec="'+esc(f.sec)+'" data-name="'+esc(f.n)+'" data-mime="'+esc(f.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(f.n)+'</span>'
      +'<span class="mt">'+esc(secTitle)+(f.path?' / '+esc(f.path):'')+'</span>'
      +starBtn(f.sec,f.id)+'</div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Favorites</div>'
    +'<div class="vtitle"><h2>Favorites.</h2><span class="meta">'+list.length+' saved</span></div></div>'
    +'<div class="list">'+(rows||'<div class="hintpad">No favorites</div>')+'</div>';
  bindRows();
}

function renderRecent(){
  current={sec:null, folder:null};
  var list=LS.get(K_REC,[]);
  var rows=list.map(function(f){
    var k=kind(f.m), secTitle=(byId[f.sec]||{}).title||'';
    var when='';
    try{ when=new Date(f.t).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}); }catch(e){}
    return '<div class="row" data-open="'+esc(f.id)+'" data-sec="'+esc(f.sec)+'" data-name="'+esc(f.n)+'" data-mime="'+esc(f.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(f.n)+'</span>'
      +'<span class="mt">'+esc(secTitle)+(f.path?' / '+esc(f.path):'')+'</span>'
      +'<span class="sz">'+esc(when)+'</span>'
      +starBtn(f.sec,f.id)+'</div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Recent</div>'
    +'<div class="vtitle"><h2>Recent.</h2><span class="meta">'+list.length+' files</span></div></div>'
    +'<div class="list">'+(rows||'<div class="hintpad">No recent files</div>')+'</div>';
  bindRows();
}

/* ---------- ozmo ---------- */
var OZCFG=null;
function ozConfig(cb){
  if(OZCFG) return cb(OZCFG);
  fetch('config.json?t='+Date.now(), {cache:'no-store'})
    .then(function(r){ return r.json(); })
    .then(function(j){
      var base=(j && (j.ozmoApiBase || (j.ozmo && j.ozmo.baseUrl))) || '';
      OZCFG={baseUrl:base, askPath:(j && j.ozmoAskPath) || '/public/ask'};
      cb(OZCFG);
    })
    .catch(function(){ OZCFG={baseUrl:'', askPath:'/public/ask'}; cb(OZCFG); });
}
function ozHist(){ return LS.get(K_OZ,[]); }
function ozSave(list){ LS.set(K_OZ, list.slice(-60)); }
function bubHtml(m){
  var cls = m.r==='u' ? 'u' : (m.r==='e' ? 'e' : 'a');
  return '<div class="bub '+cls+'">'+esc(m.t)+'</div>';
}
function renderOzmo(){
  current={sec:null, folder:null};
  var hist=ozHist();
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Ozmo</div>'
    +'<div class="vtitle"><h2>Ozmo.</h2><span class="meta" id="ozstate"></span>'
    +'<span class="acts"><button class="btn ghost" id="ozclear" type="button">Clear chat</button></span></div></div>'
    +'<div class="chat"><div class="chatlog" id="ozlog">'+hist.map(bubHtml).join('')+'</div>'
    +'<form class="chatbar" id="ozform"><input id="ozin" placeholder="Ask Ozmo" autocomplete="off" spellcheck="false" aria-label="Message Ozmo"><button class="btn ghost" type="submit">Send</button></form>'
    +'<div class="chatcfg" id="ozcfg"></div></div>';
  var log=document.getElementById('ozlog');
  log.scrollTop=log.scrollHeight;
  var stateEl=document.getElementById('ozstate');
  var cfgEl=document.getElementById('ozcfg');
  ozConfig(function(cfg){
    var ok = !!(cfg && cfg.baseUrl);
    if(stateEl) stateEl.textContent = ok ? 'connected' : 'not configured';
    if(cfgEl) cfgEl.innerHTML = ok ? '' : '<span>Ozmo isn\'t available right now.</span>';
  });
  var clr=document.getElementById('ozclear');
  if(clr) clr.onclick=function(){ ozSave([]); renderOzmo(); };
  var form=document.getElementById('ozform');
  if(form) form.onsubmit=function(ev){ ev.preventDefault(); var inp=document.getElementById('ozin'); var t=(inp.value||'').trim(); if(!t) return; inp.value=''; ozSend(t); };
}
function ozAppend(m){
  var list=ozHist(); list.push(m); ozSave(list);
  var log=document.getElementById('ozlog');
  if(!log) return;
  var d=document.createElement('div'); d.className='bub '+(m.r==='u'?'u':(m.r==='e'?'e':'a')); d.textContent=m.t;
  log.appendChild(d); log.scrollTop=log.scrollHeight;
}
function ozSend(text){
  ozAppend({r:'u', t:text, ts:Date.now()});
  var log=document.getElementById('ozlog');
  var wait=document.createElement('div'); wait.className='bub a'; wait.textContent='…';
  if(log){ log.appendChild(wait); log.scrollTop=log.scrollHeight; }
  ozConfig(function(cfg){
    if(!cfg || !cfg.baseUrl){
      if(wait) wait.remove();
      ozAppend({r:'e', t:'Ozmo isn\'t available right now.', ts:Date.now()});
      return;
    }
    var body={question:text};
    var headers={'content-type':'application/json'};
    var url=String(cfg.baseUrl).replace(/\/+$/,'')+(cfg.askPath||'/public/ask');
    fetch(url, {method:'POST', headers:headers, body:JSON.stringify(body)})
      .then(function(r){ return r.text().then(function(t){ return {ok:r.ok, status:r.status, body:t}; }); })
      .then(function(res){
        var out=res.body, parsed=null;
        try{ parsed=JSON.parse(res.body); }catch(e){}
        if(parsed && typeof parsed==='object'){
          out = parsed.answer || parsed.response || parsed.text || parsed.reply || parsed.output || parsed.message || res.body;
          if(typeof out!=='string') out=JSON.stringify(out);
        }
        if(wait) wait.remove();
        ozAppend({r: res.ok ? 'a' : 'e', t: res.ok ? (out||'(empty reply)') : ('Error '+res.status+': '+out), ts:Date.now()});
      })
      .catch(function(err){
        if(wait) wait.remove();
        ozAppend({r:'e', t:'Ozmo isn\'t available right now.', ts:Date.now()});
      });
  });
}
buildIndex();
"""

OLD_SEARCH = r"""function search(term){
  const t=term.trim().toLowerCase();
  if(!t){ route(); return; }
  const hits=[];
  DATA.sections.forEach(s=>{
    Object.keys(s.kids).forEach(fid=>{
      s.kids[fid].forEach(e=>{ if(e.n.toLowerCase().indexOf(t)>-1) hits.push({e:e,s:s,fid:fid}); });
    });
  });
  const rows = hits.slice(0,80).map(h=>{
    const k=kind(h.e.m);
    return '<div class="row" data-'+(h.e.f?'folder':'open')+'="'+h.e.i+'" data-sec="'+h.s.id+'" data-name="'+esc(h.e.n)+'" data-mime="'+esc(h.e.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(h.e.n)+'</span>'
      +'<span class="mt">'+h.s.title+'</span>'
      +'<span class="sz">'+(h.e.f?'folder':bytes(h.e.s))+'</span></div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Search</div>'
    +'<div class="vtitle"><h2>'+esc(term)+'</h2><span class="meta">'+hits.length+' results</span></div></div>'
    +'<div class="list">'+(rows||'')+'</div>';
  view.querySelectorAll('.row[data-open]').forEach(el=>el.onclick=()=>openViewer(el.dataset.open,el.dataset.name,el.dataset.mime,el.dataset.sec));
  view.querySelectorAll('.row[data-folder]').forEach(el=>el.onclick=()=>{location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder;});
}"""

NEW_SEARCH = r"""function search(term){
  const t=normSearch(term);
  if(!t){ route(); return; }
  const toks=t.split(' ').filter(Boolean);
  const hits=[];
  SEARCH.forEach(function(x){
    const hay=normSearch(x.n+' '+x.path+' '+((byId[x.sec]||{}).title||''));
    let ok=true;
    for(let i=0;i<toks.length;i++){ if(hay.indexOf(toks[i])===-1){ ok=false; break; } }
    if(ok) hits.push(x);
  });
  hits.sort(function(a,b){
    const an=normSearch(a.n).indexOf(t), bn=normSearch(b.n).indexOf(t);
    const aName=an===0, bName=bn===0;
    if(aName!==bName) return aName?-1:1;
    return (b.d||'').localeCompare(a.d||'');
  });
  const rows=hits.slice(0,120).map(function(x){
    const k=kind(x.m);
    const secTitle=(byId[x.sec]||{}).title||'';
    return '<div class="row" data-'+(x.f?'folder':'open')+'="'+esc(x.id)+'" data-sec="'+esc(x.sec)+'" data-name="'+esc(x.n)+'" data-mime="'+esc(x.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(x.n)+'</span>'
      +'<span class="mt">'+esc(secTitle)+(x.path?' / '+esc(x.path):'')+'</span>'
      +'<span class="sz">'+(x.f?'folder':bytes(x.s))+'</span>'
      +starBtn(x.sec,x.id)+'</div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Search</div>'
    +'<div class="vtitle"><h2>'+esc(term)+'</h2><span class="meta">'+hits.length+' results</span></div></div>'
    +'<div class="list">'+(rows||'<div class="hintpad">Nothing matched</div>')+'</div>';
  bindRows();
}"""

OLD_ROUTE = r"""function route(){
  const h=location.hash.replace(/^#\/?/,'');
  const parts=h.split('/').filter(Boolean);
  document.querySelectorAll('nav a').forEach(a=>a.classList.remove('on'));
  if(!parts.length){ renderHome(); return; }
  renderSection(parts[0], parts[1]||null);
}"""

NEW_ROUTE = r"""function markTab(t){ const a=document.querySelector('nav a[data-tab="'+t+'"]'); if(a) a.classList.add('on'); }
function route(){
  const h=location.hash.replace(/^#\/?/,'');
  const parts=h.split('/').filter(Boolean);
  document.querySelectorAll('nav a').forEach(a=>a.classList.remove('on'));
  if(!parts.length){ renderHome(); return; }
  if(parts[0]==='fav'){ markTab('fav'); renderFavs(); return; }
  if(parts[0]==='recent'){ markTab('recent'); renderRecent(); return; }
  if(parts[0]==='ozmo'){ markTab('ozmo'); renderOzmo(); return; }
  renderSection(parts[0], parts[1]||null);
}"""

OLD_BIND = r"""function bindRows(){
  view.querySelectorAll('.fcard').forEach(el=>{
    el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; };
  });
  view.querySelectorAll('.row[data-open]').forEach(el=>{
    el.onclick=()=>openViewer(el.dataset.open, el.dataset.name, el.dataset.mime, el.dataset.sec);
  });
}"""

NEW_BIND = r"""function bindRows(){
  view.querySelectorAll('.fcard').forEach(el=>{
    el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; };
  });
  view.querySelectorAll('.row[data-folder]').forEach(el=>{
    el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; };
  });
  view.querySelectorAll('.row[data-open]').forEach(el=>{
    el.onclick=()=>openViewer(el.dataset.open, el.dataset.name, el.dataset.mime, el.dataset.sec);
  });
  view.querySelectorAll('[data-star]').forEach(el=>{
    el.onclick=function(ev){
      ev.preventDefault(); ev.stopPropagation();
      const on=toggleFav(el.dataset.star);
      applyStars();
      toast(on?'Added to favorites':'Removed from favorites');
      if((location.hash||'').indexOf('#/fav')===0) renderFavs();
    };
  });
  view.querySelectorAll('[data-cp]').forEach(el=>{
    el.onclick=function(ev){
      ev.preventDefault(); ev.stopPropagation();
      const parts=el.dataset.cp.split('|');
      copyText(pageUrl(parts[0],parts[1]),'Link copied');
    };
  });
  const cl=document.getElementById('cplink');
  if(cl) cl.onclick=function(){ copyText(pageUrl(current.sec,current.folder),'Link copied'); };
  const cs=document.getElementById('csv');
  if(cs) cs.onclick=function(){ downloadCsv(current.sec,current.folder); };
}"""

OLD_OPENVIEWER = r"""function openViewer(id, name, mime, secId){"""
NEW_OPENVIEWER = r"""function openViewer(id, name, mime, secId){
  if(secId) pushRecent(secId, id);"""

OLD_FROW = """      +'<span class="op"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></span></div>';"""
NEW_FROW = """      +starBtn(sec.id,e.i)
      +'<span class="op"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></span></div>';"""

OLD_FCARD = """      +(hint?'<span class="hint">'+esc(hint)+'</span>':'')+'</span></div>';"""
NEW_FCARD = """      +(hint?'<span class="hint">'+esc(hint)+'</span>':'')+'</span>'
      +'<span class="fx">'+starBtn(sec.id,e.i)
      +'<button class="cp" data-cp="'+esc(sec.id+'|'+e.i)+'" type="button" aria-label="Copy link" title="Copy link">'+LINKICON+'</button></span></div>';"""

OLD_ACTS = """    +'<span class="acts"><a class="btn" href="'+driveUrl+'" target="_blank" rel="noopener">Open in Drive'"""
NEW_ACTS = """    +'<span class="acts">'+(folderId?'<button class="btn ghost" id="cplink" type="button">Copy link</button>':'')
    +'<button class="btn ghost" id="csv" type="button">Export CSV</button>'
    +'<a class="btn" href="'+driveUrl+'" target="_blank" rel="noopener">Open in Drive'"""

CSS_ANCHOR = '@media(max-width:720px){nav{flex-wrap:nowrap;width:100%;gap:2px;justify-content:space-between;margin-left:0}nav a{padding:8px 8px;font-size:12px;gap:7px}}\n'
ROUTER_ANCHOR = '/* ---------- router ---------- */'

rep(CSS_ANCHOR, CSS_ANCHOR + CSS_ADD)
rep('    </nav>', NAV_ADD + '    </nav>')
rep(ROUTER_ANCHOR, JS_ADD + '\n' + ROUTER_ANCHOR)
rep(OLD_SEARCH, NEW_SEARCH)
rep(OLD_ROUTE, NEW_ROUTE)
rep(OLD_BIND, NEW_BIND)
rep(OLD_OPENVIEWER, NEW_OPENVIEWER)
rep(OLD_FROW, NEW_FROW)
rep(OLD_FCARD, NEW_FCARD)
rep(OLD_ACTS, NEW_ACTS)

open(p, 'w', encoding='utf-8').write(s)
print('patched bytes:', len(s) - len(orig))
