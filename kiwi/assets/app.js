(()=>{
const root=document.body.dataset.root,q=document.getElementById('q'),res=document.getElementById('res');
document.getElementById('burger').onclick=()=>document.body.classList.toggle('open');
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const mark=(s,words)=>words.reduce((a,w)=>a.replace(new RegExp(w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'),'\u0001$&\u0002'),s);
const paint=s=>esc(s).replace(/\u0001/g,'<mark>').replace(/\u0002/g,'</mark>');
let sel=-1;
q.addEventListener('input',()=>{
 const words=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);sel=-1;
 if(!words.length){res.style.display='none';return}
 const found=(window.WIKI||[]).map(e=>{const all=(e[1]+' '+e[2]+' '+e[3]).toLowerCase();
  if(!words.every(w=>all.includes(w)))return null;
  let score=0;words.forEach(w=>{if(e[1].toLowerCase().includes(w))score+=10;if(e[2].toLowerCase().includes(w))score+=5;score+=Math.min(4,all.split(w).length-1)});
  return [score,e]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,12);
 res.innerHTML=found.length?found.map(([,e])=>{const at=Math.max(0,e[3].toLowerCase().indexOf(words[0])-50);
  return '<a href="'+root+e[0]+'"><b>'+esc(e[1])+'</b>'+(e[2]?' › '+esc(e[2]):'')+'<small>'+(at?'…':'')+paint(mark(e[3].slice(at,at+150),words))+'…</small></a>'}).join('')
  :'<div class="none">'+(document.body.dataset.none||'Нічого не знайдено')+'</div>';
 res.style.display='block';
});
q.addEventListener('keydown',e=>{const a=[...res.querySelectorAll('a')];
 if(e.key==='Escape'){res.style.display='none';q.blur()}
 if(!a.length)return;
 if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach((x,i)=>x.classList.toggle('sel',i===sel));a[sel].scrollIntoView({block:'nearest'})}
 if(e.key==='Enter')a[Math.max(sel,0)].click();
});
res.addEventListener('click',()=>{res.style.display='none'});
document.addEventListener('click',e=>{if(!e.target.closest('.search'))res.style.display='none'});
document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus()}});
const subs=[...document.querySelectorAll('nav ul.sub a')],heads=[...document.querySelectorAll('article h3[id]')];
const spy=()=>{let cur=heads[0];heads.forEach(h=>{if(h.getBoundingClientRect().top<130)cur=h});subs.forEach(a=>a.classList.toggle('on',cur&&a.hash==='#'+cur.id))};
addEventListener('scroll',spy,{passive:true});spy();
const on=document.querySelector('nav a.on');if(on){const n=document.getElementById('tree');n.scrollTop=Math.max(0,on.offsetTop-n.clientHeight/2)}
})();
