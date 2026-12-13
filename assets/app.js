{
const root=document.documentElement;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const safeUrl=u=>/^https?:\/\//i.test(u||'')||/^[\w\-./]+\.html(#[\w-]*)?$/.test(u||'')?u:'';
const md=t=>esc(t).split(/\n{2,}/).map(p=>'<p>'+p.replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g,(m,a,h)=>`<a href="${h}" target="_blank" rel="noopener">${a}</a>`).replace(/\n/g,'<br>')+'</p>').join('');
const link=(s)=>{const u=safeUrl(s.url);return u?`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(s.title)}</a>`:esc(s.title)};
/* preview mode: the admin page puts unsaved edits in this browser's localStorage */
const PV=/[?&]preview=1\b/.test(location.search);
let PVD=null;try{if(PV)PVD=JSON.parse(localStorage.getItem('tjPreview')||'null')}catch(e){}
if(PV){addEventListener('storage',e=>{if(e.key==='tjPreview')location.reload()});document.documentElement.classList.add('preview')}
const get=f=>{const k=f.replace(/^data\//,'').replace(/\.json$/,'');if(PVD&&PVD[k]&&typeof PVD[k]==='object')return Promise.resolve(JSON.parse(JSON.stringify(PVD[k])));return fetch(f,{cache:'no-cache'}).then(r=>{if(!r.ok)throw new Error(f);return r.json()})};
const EN={'教職員':'Faculty','學生':'Students','畢業後遭關押':'Alumni','黑名單':'Blacklisted','木柵相關':'Muzha'};
const COL={'教職員':'g1','學生':'g2','畢業後遭關押':'g3','黑名單':'g4','木柵相關':'g5'};
const ST=s=>`<span class="badge${s==='待查'?' warn':''}">${esc(s||'初稿')}</span>`;

/* reveal */
const io='IntersectionObserver' in window&&!reduce?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'}):null;
const reveal=()=>document.querySelectorAll('.rv:not(.in)').forEach((el,i)=>{if(io){el.style.transitionDelay=Math.min(i%6*60,300)+'ms';io.observe(el)}else el.classList.add('in')});

/* chrome: progress bar, back-to-top */
const bar=document.createElement('div');bar.className='bar';document.body.prepend(bar);
const top=document.createElement('button');top.className='totop';top.type='button';top.setAttribute('aria-label','回到頂端');top.textContent='↑';document.body.append(top);
top.addEventListener('click',()=>scrollTo({top:0,behavior:reduce?'auto':'smooth'}));
const onScroll=()=>{const h=document.documentElement.scrollHeight-innerHeight;bar.style.width=(h>0?scrollY/h*100:0)+'%';top.classList.toggle('show',scrollY>600)};
addEventListener('scroll',onScroll,{passive:true});onScroll();


requestAnimationFrame(()=>requestAnimationFrame(()=>root.classList.add('ready')));
const page=document.body.dataset.page;

/* editable texts: data/site.json › texts */
get('data/site.json').then(s=>{const T=s.texts||{};document.querySelectorAll('[data-t]').forEach(el=>{const v=T[el.dataset.t];if(typeof v!=='string'||!v.trim())return;
 if(el.classList.contains('h-v')){el.setAttribute('aria-label',v);el.innerHTML=[...v].map((c,i)=>`<span style="--i:${i}">${esc(c)}</span>`).join('')}
 else if(el.dataset.t==='home_sub')el.innerHTML=esc(v).replace(/\n/g,'<br>');
 else el.textContent=v})}).catch(()=>{});

/* HOME: layout from data/site.json */
if(page==='home')get('data/site.json').then(s=>{const L=s.layout||{};const N=['壹','貳','參','肆','伍','陸','柒','捌','玖','拾'];
 const line=document.querySelector('.h-line');if(line&&L.home_line)line.textContent=L.home_line;
 const idx=document.querySelector('.h-idx'),items=(L.home_index||[]).filter(x=>x&&x.label&&safeUrl(x.href));
 if(idx&&items.length)idx.innerHTML=items.map((x,i)=>`<li><a href="${esc(safeUrl(x.href))}"><i>${N[i]||i+1}</i><b>${esc(x.label)}</b><span class="mono">${esc(x.en||'')}</span><em aria-hidden="true">→</em></a></li>`).join('');
}).catch(()=>{});

/* ABOUT */
if(page==='about')Promise.all([get('data/site.json'),get('data/events.json'),get('data/victims.json')]).then(([s,ev,v])=>{
 const by=Object.fromEntries(v.victims.map(x=>[x.slug,x.name]));
 const N=['壹','貳','參','肆','伍','陸','柒','捌','玖','拾'];
 document.getElementById('intro').innerHTML=`<p class="lead rv">${esc(s.intro)}</p><dl class="meta rv"><div><dt>執行單位</dt><dd>${esc(s.org)}</dd></div><div><dt>計畫期程</dt><dd>${esc(s.period)}</dd></div></dl>`;
 const desc={'走讀':ev.walk_intro,'真人圖書館':ev.library_intro};
 const evs=t=>{const L=ev.events.filter(e=>e.type===t);return L.length?`<ul class="evl">${L.map(e=>{const u=safeUrl(e.link);return `<li><b>${esc(e.title)}</b><span>${esc(e.place)}</span><span class="when">${esc(e.date)}</span>${u?`<a class="go" href="${esc(u)}" target="_blank" rel="noopener">報名 →</a>`:''}</li>`}).join('')}</ul>`:''};
 const stops=t=>t!=='走讀'||!ev.stops?.length?'':`<details class="route"${(s.layout||{}).about_route_open?' open':''}><summary>走讀候選地點 ${ev.stops.length} 處</summary><ol class="stops">${ev.stops.map(p=>`<li><div><b>${esc(p.name)}</b><p>${esc(p.text)}</p>${(p.victims||[]).filter(x=>by[x]).length?`<div class="who">${p.victims.filter(x=>by[x]).map(x=>`<a href="people.html#${esc(x)}">${esc(by[x])}</a>`).join('')}</div>`:''}</div></li>`).join('')}</ol></details>`;
 document.getElementById('plan').innerHTML=s.actions.map((a,i)=>`<li class="rv"><span class="no">${N[i]||i+1}</span><div><h4>${esc(a.title)}</h4><p>${esc(desc[a.title]||a.text)}</p>${evs(a.title)}${stops(a.title)}</div></li>`).join('');
 document.getElementById('notice').textContent=s.notice;
 reveal();
}).catch(fail);

/* PEOPLE */
if(page==='people')Promise.all([get('data/victims.json'),get('data/site.json').catch(()=>({}))]).then(([d,s])=>{
 if((s.layout||{}).people_show_status===false)document.body.classList.add('nostatus');
 const V=d.victims,side=document.getElementById('side'),main=document.getElementById('main'),btn=document.getElementById('menubtn');
 const groups=d.groups.filter(g=>V.some(v=>v.group===g));
 side.innerHTML=`<label class="search"><span class="sr">搜尋前輩</span><input id="q" type="search" placeholder="搜尋姓名、案件" autocomplete="off"></label><ul><li><a class="all" href="#" data-s="">全部前輩 <small>${V.length}</small></a></li></ul>`+groups.map(g=>`<h3><span>${esc(g)}</span><span>${esc(EN[g]||'')}</span></h3><ul>${V.filter(v=>v.group===g).map(v=>`<li><a href="#${esc(v.slug)}" data-s="${esc(v.slug)}" data-k="${esc(v.name+v.tag+v.lead)}">${esc(v.name)} <small>${esc(v.life||'')}</small></a></li>`).join('')}</ul>`).join('');
 side.querySelector('#q').addEventListener('input',e=>{const q=e.target.value.trim();side.querySelectorAll('a[data-k]').forEach(a=>a.parentElement.hidden=q&&!a.dataset.k.includes(q))});
 const setOpen=o=>{side.classList.toggle('open',o);btn.setAttribute('aria-expanded',o);btn.querySelector('b').textContent=o?'收起 ▴':'選單 ▾';document.body.classList.toggle('lock',o)};
 btn.addEventListener('click',()=>setOpen(!side.classList.contains('open')));
 const overview=()=>groups.map(g=>{const L=V.filter(v=>v.group===g);return `<section class="group rv"><div class="ghead ${COL[g]}"><span class="en">${esc(EN[g]||g)}</span><span class="zh">${esc(g)}</span><span class="n">${L.length} 位</span></div><div class="cards">${L.map(v=>`<a class="card" href="#${esc(v.slug)}"><span class="no mono">${String(V.indexOf(v)+1).padStart(2,'0')}</span><b>${esc(v.name)}</b><span>${esc(v.tag)}</span><span>${esc(v.life||'')}</span><span class="st">${ST(v.status)}</span></a>`).join('')}</div></section>`}).join('');
 const entry=v=>{const i=V.indexOf(v),p=V[(i-1+V.length)%V.length],n=V[(i+1)%V.length],pg=safeUrl(v.page);
  return `<article><header class="ehead"><div class="nm"><h2>${esc(v.name)}</h2><div class="meta"><span>${esc(v.life||'')}</span><span>${esc(v.tag)}</span>${ST(v.status)}</div></div><div class="grp"><span class="en">${esc(EN[v.group]||'')}</span><span>${esc(v.group)}</span></div></header>
  <p class="lead">${esc(v.lead)}</p>
  ${v.facts?.length?`<dl class="facts">${v.facts.map(f=>`<div><dt>${esc(f.k)}</dt><dd>${esc(f.v)}</dd></div>`).join('')}</dl>`:''}
  ${pg?`<div class="esec"><a class="btn acc" href="${esc(pg)}">看完整辭條初稿與專題分析 <span class="arw">→</span></a></div>`:''}
  ${v.timeline?.length?`<section class="esec rv"><h3>Timeline<small>大事紀</small></h3><ol class="tl">${v.timeline.map(t=>`<li><span class="d">${esc(t.date)}</span><span>${esc(t.text)}</span></li>`).join('')}</ol></section>`:''}
  ${v.body?`<section class="esec rv"><h3>Notes<small>待查與說明</small></h3><div class="body">${md(v.body)}</div></section>`:''}
  ${v.sources?.length?`<section class="esec rv"><h3>Sources<small>資料來源</small></h3><ul class="src">${v.sources.map(s=>`<li>${link(s)}</li>`).join('')}</ul></section>`:''}
  <nav class="pn" aria-label="上一位與下一位"><a href="#${esc(p.slug)}"><span class="mono">← 上一位</span><b>${esc(p.name)}</b></a><a href="#${esc(n.slug)}"><span class="mono">下一位 →</span><b>${esc(n.name)}</b></a></nav></article>`};
 const route=()=>{const s=decodeURIComponent(location.hash.slice(1)),v=V.find(x=>x.slug===s);
  main.innerHTML=`<div class="fade">${v?entry(v):overview()}</div>`;
  document.title=(v?v.name+'｜前輩資訊':'前輩資訊')+'｜「政」在轉型中';
  side.querySelectorAll('a[data-s]').forEach(a=>a.setAttribute('aria-current',a.dataset.s===(v?v.slug:'')));
  btn.querySelector('span').textContent=v?v.name:'全部前輩';
  setOpen(false);
  if(v)scrollTo({top:0});reveal()};
 addEventListener('hashchange',route);route();
}).catch(fail);

/* RESOURCES */
if(page==='resources')Promise.all([get('data/site.json'),get('data/victims.json')]).then(([s,d])=>{
 document.getElementById('bypeople').innerHTML=d.victims.filter(v=>v.sources?.length).map(v=>`<li class="rv" style="display:block"><a href="people.html#${esc(v.slug)}"><b>${esc(v.name)}</b></a><ul class="src">${v.sources.map(x=>`<li>${link(x)}</li>`).join('')}</ul></li>`).join('');
 document.getElementById('more').innerHTML=s.more.map(m=>`<div class="rv"><h3>${esc(m.title)}</h3><p>${esc(m.text)}</p><span class="badge">${esc(m.status)}</span></div>`).join('');
 reveal();
}).catch(fail);

function fail(e){const m=document.getElementById('main')||document.querySelector('.wrap');if(m)m.insertAdjacentHTML('afterbegin','<p class="note">資料讀取失敗，請重新整理頁面。</p>');console.error(e)}
reveal();
}
