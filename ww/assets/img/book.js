// Makes the ported help book work. Navigation happens inside the page; anything
// that would act on the game only says what it would do.
(()=>{
const book=document.querySelector('.bk');
if(!book)return;
const stage=book.parentNode, scroller=stage.parentNode;
const toast=document.querySelector('.bk-toast'), tip=document.querySelector('.bk-tip');
const $=(s,r=book)=>r.querySelector(s), $$=(s,r=book)=>[...r.querySelectorAll(s)];
let page='home', picked=null, timer=0;
const chosen={};   // selected spell per class

function fit(){
  // whole book with its bookmarks on screen when the window allows
  const k=Math.max(.6,Math.min(1.1,scroller.clientWidth/800,(innerHeight-120)/630));
  book.style.transform='scale('+k+')';
  shrink();
  const tip=page.startsWith('spells-')&&$('[data-pg="'+page+'"] [data-classtip]');
  const h=72+(tip?536+tip.offsetHeight+8:545);
  stage.style.width=800*k+'px';
  stage.style.height=h*k+'px';
}
// long texts get a smaller font instead of running off the paper
function shrink(){
  $$('.fit').forEach(el=>{
    if(!el.offsetParent)return;
    el.style.fontSize='';
    let size=parseFloat(getComputedStyle(el).fontSize);
    while((el.scrollHeight>+el.dataset.h || el.scrollWidth>+el.dataset.w) && size>10){size-=.5;el.style.fontSize=size+'px'}
  });
}
function say(text){
  if(!text)return;
  toast.querySelector('span').textContent=text;
  toast.hidden=false;
  clearTimeout(timer);
  timer=setTimeout(()=>toast.hidden=true,9000);
}
function go(to){
  page=to;
  $$('.pg[data-pg]').forEach(p=>p.hidden=p.dataset.pg!==to);
  // as in the game: the cover has no plain canvas, the spell pages have the class tabs and no Exit mark
  const spells=to.startsWith('spells-');
  $('.canvas').hidden=to==='home';
  $('[data-tabs]').hidden=!spells;
  $('[data-exit]').hidden=spells;
  document.querySelector('[data-guidenote]').hidden=to!=='guide';
  $('[data-cfg]').hidden=!spells;
  tip.hidden=true;
  fit();
}
function pick(c){
  picked=c==='empty'?picked:c;
  const pg=$('[data-pg="classes"]');
  $$('[data-sub]',pg).forEach(s=>s.hidden=s.dataset.sub!==c);
  $$('[data-pick]',pg).forEach(b=>b.classList.toggle('on',b.dataset.pick===c&&c!=='empty'));
  shrink();
}
function select(pg,i){
  chosen[pg.dataset.pg]=i;
  const right=$('[data-card]',pg).parentNode;
  $('[data-empty]',right).hidden=true;
  $$('[data-card]',right).forEach(c=>c.hidden=c.dataset.card!==String(i));
  shrink();
}
function paint(icon,frame){
  icon.dataset.frame=frame;
  icon.style.backgroundPosition=-(frame%16)*32+'px '+-Math.floor(frame/16)*32+'px';
}
function assign(slot,clear){
  const id=slot.closest('.pg').dataset.pg, name=id.slice(7);
  const content=$('.pg.z10[data-pg="'+id+'"]');
  const i=chosen[id] ?? 0;
  const card=$('[data-card="'+i+'"]',content) || $('[data-card]',content);
  const list=frames[name.toLowerCase()];
  const idx=clear?Math.min(19,list.length-1):+card.dataset.card;
  setSlot(slot,name.toLowerCase(),idx);
  say((clear?book.dataset.clear:book.dataset.assign)
    .replace('{s}',card.dataset.name).replace('{k}',slot.dataset.key).replace('{c}',name));
}

// ---- WW_PlayerPrefs.cfg
const dlg=document.querySelector('.bk-cfg'), area=dlg.querySelector('textarea'),
      status=dlg.querySelector('.status'), file=dlg.querySelector('input[type=file]');
const frames=JSON.parse(dlg.dataset.classes);
let extra=[];   // lines of an imported file that are not hotbars, e.g. "class config"
const slotsOf=cls=>{
  const name=$$('.pg.z14[data-pg]').find(p=>p.dataset.pg.slice(7).toLowerCase()===cls);
  return $$('[data-slot]',name);
};
function setSlot(slot,cls,idx){
  slot.dataset.idx=idx;
  paint(slot.firstElementChild,frames[cls][idx]);
}
function toConfig(){
  const lines=[];
  Object.keys(frames).forEach(cls=>slotsOf(cls).forEach(s=>lines.push(cls+' hotkey'+s.dataset.slot+' = '+s.dataset.idx)));
  return lines.concat(extra).join('\n')+'\n';
}
function fromConfig(text){
  const found={}, rest=[];
  text.replace(/^﻿/,'').split(/\r?\n/).forEach(line=>{
    const m=line.match(/^\s*([^=#]+?)\s*=\s*(.*?)\s*;?\s*$/);
    if(!m)return;
    const k=m[1].match(/^(\w+) hotkey(\d+)$/);
    if(k&&frames[k[1]])(found[k[1]]=found[k[1]]||{})[+k[2]]=parseInt(m[2],10);
    else rest.push(m[1]+' = '+m[2]);
  });
  const n=Object.keys(found).length;
  if(!n)return status.textContent=dlg.dataset.bad;
  extra=rest;
  // the game's own rule: a missing key means the cell's number, and nothing goes past the last spell
  Object.keys(frames).forEach(cls=>slotsOf(cls).forEach(s=>{
    const i=+s.dataset.slot, v=(found[cls]||{})[i];
    setSlot(s,cls,Math.min(v>=0?v:i,frames[cls].length-1));
  }));
  area.value=toConfig();
  status.textContent=dlg.dataset.ok.replace('{n}',n);
}
file.addEventListener('change',()=>{
  if(!file.files[0])return;
  file.files[0].text().then(fromConfig);
  file.value='';
});
dlg.addEventListener('click',ev=>{
  if(ev.target===dlg)return dlg.close();
  const b=ev.target.closest('[data-act]');
  if(!b)return;
  const act=b.dataset.act;
  if(act==='close')dlg.close();
  if(act==='apply')fromConfig(area.value);
  if(act==='save'){
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([toConfig()],{type:'text/plain'}));
    a.download='WW_PlayerPrefs.cfg';
    a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),1000);
  }
  if(act==='copy'){
    area.value=toConfig();
    const done=()=>status.textContent=dlg.dataset.copied;
    const old=()=>{area.select();document.execCommand('copy');done()};
    navigator.clipboard?navigator.clipboard.writeText(area.value).then(done,old):old();
  }
});

book.addEventListener('click',ev=>{
  const b=ev.target.closest('button');
  if(!b)return;
  const d=b.dataset;
  if('go' in d)return go(d.go);
  if('cfg' in d){area.value=toConfig();status.textContent='';dlg.showModal();area.scrollTop=0;return}
  if('tab' in d)return go('spells-'+d.tab);
  if('spells' in d)return go('spells-'+(picked||'Wizard'));
  if('pick' in d)return pick(d.pick);
  if('selectbtn' in d){
    const s=$('[data-select="'+(picked||'Wizard')+'"]');
    return say(s.textContent);
  }
  if('spell' in d)return select(b.closest('.pg'),+d.spell);
  if('slot' in d)return assign(b,false);
  if('toggle' in d){
    const on=!b.classList.toggle('isoff',b.classList.contains('ison'));
    b.classList.toggle('ison',on);
    b.textContent=on?d.on:d.off;
    if('hud' in d)book.classList.toggle('hud-icons',on);
    return say(on?d.msgOn:d.msgOff);
  }
  say(d.msg);
});
book.addEventListener('contextmenu',ev=>{
  const slot=ev.target.closest('[data-slot]');
  if(slot){ev.preventDefault();assign(slot,true)}
});
$$('.rng').forEach(r=>{
  const label=r.previousElementSibling.querySelector('b');
  const show=()=>label.textContent=r.value;
  show();
  r.addEventListener('input',show);
  r.addEventListener('change',()=>say(+r.value===0&&r.dataset.zero?r.dataset.zero
    :r.dataset.msg.replace('{v}',r.value).replace('{m}',(0.3+0.1*r.value).toFixed(1))));
});
// attribute tooltips
const hide=()=>tip.hidden=true;
const showTip=el=>{
  const r=el.getBoundingClientRect();
  tip.textContent=el.dataset.tip;
  tip.hidden=false;
  tip.style.left=Math.max(8,Math.min(innerWidth-270,r.left))+'px';
  tip.style.top=r.bottom+6+'px';
};
$$('[data-tip]').forEach(el=>{
  el.addEventListener('mouseenter',()=>showTip(el));
  el.addEventListener('focus',()=>showTip(el));
  el.addEventListener('click',ev=>{ev.stopPropagation();showTip(el)});
  el.addEventListener('mouseleave',hide);
  el.addEventListener('blur',hide);
});
addEventListener('scroll',hide,{passive:true});
toast.querySelector('button').onclick=()=>toast.hidden=true;
addEventListener('resize',fit);
// the book's fonts load when first shown: measure again once they are in
if(document.fonts){document.fonts.ready.then(fit);document.fonts.addEventListener('loadingdone',fit)}
fit();
})();
