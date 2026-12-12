// Remembers the language of the page being viewed, so the mod list opens in it.
(()=>{
const lang=document.documentElement.lang==='uk'?'ua':document.documentElement.lang;
const save=()=>{try{localStorage.setItem('kagModsLang',lang)}catch(e){}};
save();
addEventListener('pageshow',save);
})();
