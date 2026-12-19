{
 /* 언어 바꾸기: 페이지를 새로 열지 않고 게임을 그 자리에서 다시 시작함 (아티팩트 안에서도 되게) */
 const EN=__EN__;
 const W=window,D=document,UI=D.getElementById('sb-ui').textContent,CODE=D.getElementById('sb-game').textContent;
 let lang='ko',GEN=0;
 const h=location.hash.slice(1),ko=/^ko/i.test(navigator.language||'');
 if(h==='en'||h==='ko')lang=h;else{let v=null;try{v=localStorage.getItem('sb_lang')}catch(e){}lang=v==='en'||v==='ko'?v:ko?'ko':'en'}
 const tr=t=>{if(lang!=='en')return t;for(const [k,v] of EN)t=t.split(k).join(v);return t};
 // 이전 판의 이벤트·타이머·애니메이션·오디오는 언어를 바꾸면 전부 멈추게
 const wrapAdd=tg=>{const o=tg.addEventListener.bind(tg);tg.addEventListener=function(t,f,op){const g=GEN;return o(t,function(e){if(g===GEN)return f.call(this,e)},op)}};
 wrapAdd(W);wrapAdd(D);
 const oSI=W.setInterval.bind(W),oST=W.setTimeout.bind(W),oRAF=W.requestAnimationFrame.bind(W),ivs=[],acs=[];
 W.setInterval=(f,ms,...a)=>{const g=GEN,id=oSI(()=>{if(g===GEN)f(...a)},ms);ivs.push(id);return id};
 W.setTimeout=(f,ms,...a)=>{const g=GEN;return oST(()=>{if(g===GEN&&typeof f==='function')f(...a)},ms)};
 W.requestAnimationFrame=f=>{const g=GEN;return oRAF(t=>{if(g===GEN)f(t)})};
 const OAC=W.AudioContext||W.webkitAudioContext;
 if(OAC){const C=function(...a){const c=new OAC(...a);acs.push(c);return c};C.prototype=OAC.prototype;W.AudioContext=C;if(W.webkitAudioContext)W.webkitAudioContext=C}
 function boot(){
  GEN++;ivs.splice(0).forEach(id=>clearInterval(id));acs.splice(0).forEach(c=>{try{c.close()}catch(e){}});
  for(const n of [...D.body.childNodes])if(!(n.nodeType===1&&n.hasAttribute('data-sb')))n.remove();
  D.documentElement.lang=lang;
  D.body.insertAdjacentHTML('afterbegin',tr(UI));
  const s=D.createElement('script');s.textContent=tr(CODE);D.body.appendChild(s);
  const b=D.getElementById('langbtn');
  if(b)b.onclick=()=>{lang=lang==='en'?'ko':'en';try{localStorage.setItem('sb_lang',lang)}catch(e){}try{history.replaceState(null,'','#'+lang)}catch(e){}boot()};
 }
 boot();
}
