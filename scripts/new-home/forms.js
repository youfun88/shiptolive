/* Forms on the redesign preview. Same submit logic, endpoint, messages and payload as assets/v2/site.js (live site):
   form[data-form="project"] (project inquiry) and form[data-form="check"] (free AI check). Inlined only on pages that have a form. */
(function(){
  var zh=document.documentElement.lang.indexOf('zh')===0;
  function $(s,c){return (c||document).querySelector(s);}
  function $$(s,c){return [].slice.call((c||document).querySelectorAll(s));}
  // ?need=ai|web|software|crm|integration|ai-support|other preselects the inquiry type
  try{var need=new URLSearchParams(location.search).get('need');if(need){var r=$('form[data-form="project"] input[name="need"][value="'+need+'"]');if(r)r.checked=true;}}catch(e){}
  var emailRe=/^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var T=zh?{
    req:'請填寫必填欄位（姓名、正確的 Email，以及標示必填的項目）。',
    ok:function(n){return '謝謝您，'+n+'！已收到，我們會在 1–2 個工作天內回覆。';},
    fail:'抱歉，沒有送出成功。請直接寫信到 yufan@shiptolive.com。',
    sending:'送出中…',
    fReq:'請填寫這個欄位。',
    fEmail:'Email 格式不正確，請再檢查一次。'
  }:{
    req:'Please fill in the required fields (name, a valid email, and anything marked required).',
    ok:function(n){return 'Thanks, '+n.split(/\s+/)[0]+"! We'll reply within 1–2 business days.";},
    fail:"Sorry, that didn't go through. Please email yufan@shiptolive.com directly.",
    sending:'Sending…',
    fReq:'Please fill in this field.',
    fEmail:'This email address does not look right.'
  };
  // per-field errors: red border (forms.css), aria-invalid, and a message inside the field's label tied by aria-describedby.
  // The message is aria-hidden so it stays out of the field's name; aria-describedby still reads it.
  var uid=0;
  function clearErr(el){
    if(!el.hasAttribute('aria-invalid'))return;
    el.removeAttribute('aria-invalid');
    var m=el.errEl;if(m&&m.parentNode)m.parentNode.removeChild(m);el.errEl=null;
    var d=(el.getAttribute('aria-describedby')||'').split(' ').filter(function(x){return x&&(!m||x!==m.id);}).join(' ');
    if(d)el.setAttribute('aria-describedby',d);else el.removeAttribute('aria-describedby');
  }
  function setErr(el,msg){
    clearErr(el);
    var m=document.createElement('span');m.className='fld-err';m.id='fld-err-'+(++uid);m.setAttribute('aria-hidden','true');m.textContent=msg;
    (el.closest('.fld')||el.parentNode).appendChild(m);el.errEl=m;
    el.setAttribute('aria-invalid','true');
    el.setAttribute('aria-describedby',((el.getAttribute('aria-describedby')||'')+' '+m.id).trim());
  }
  function fieldErr(el){
    var val=String(el.value||'').trim();
    if(el.required&&!val)return T.fReq;
    if(el.name==='email'&&val&&!emailRe.test(val))return T.fEmail;
    return '';
  }
  $$('form[data-form]').forEach(function(form){
    var kind=form.getAttribute('data-form'),status=$('.status',form),btn=$('button[type="submit"]',form);
    var check=function(e){var el=e.target;if(el.hasAttribute&&el.hasAttribute('aria-invalid')){var m=fieldErr(el);if(!m)clearErr(el);}};
    form.addEventListener('input',check);form.addEventListener('change',check);
    form.addEventListener('submit',function(e){
      e.preventDefault();
      status.className='status';status.textContent='';
      var v=function(n){var el=form.elements[n];return el?String(el.value||'').trim():'';};
      var name=v('name'),email=v('email'),topic,message,bad=null;
      $$('input,textarea,select',form).forEach(function(el){
        if(el.name==='_honey')return;
        var m=fieldErr(el);
        if(m){setErr(el,m);if(!bad)bad=el;}else clearErr(el);
      });
      if(bad){status.textContent=T.req;status.classList.add('err');bad.focus();return;}
      if(kind==='check'){
        topic=zh?'免費 AI 曝光檢測':'Free AI visibility check';
        var lines=zh
          ?['網站：'+v('site'),'主要服務城市：'+v('city'),'客戶最常問的問題：'+(v('questions')||'（未填）'),'競爭同業：'+(v('rivals')||'（未填）')]
          :['Website: '+v('site'),'Main city served: '+v('city'),'Top customer questions: '+(v('questions')||'(none)'),'Competitors: '+(v('rivals')||'(none)')];
        if(v('note'))lines.push((zh?'其他說明：':'Notes: ')+v('note'));
        message=lines.join('\n');
      }else{
        var chosen=$('input[name="need"]:checked',form);
        topic=chosen?chosen.getAttribute('data-label'):(zh?'其他需求':'Other');
        message=v('message');
        if(v('company'))message=(zh?'公司：':'Company: ')+v('company')+'\n'+message;
      }
      var okMsg=T.ok(name);
      if(v('_honey')){form.reset();status.textContent=okMsg;status.classList.add('ok');return;}
      btn.disabled=true;var label=btn.textContent;btn.textContent=T.sending;
      var ft={};try{ft=JSON.parse(localStorage.getItem('stl_first_touch')||'{}')||{};}catch(err){}
      fetch('https://admin.shiptolive.com/api/contact',{
        method:'POST',headers:{'Content-Type':'text/plain'},
        body:JSON.stringify({name:name,email:email,topic:topic,message:message,heard:(function(){var h=form.elements.heard;return h&&h.value?h.value+': '+h.options[h.selectedIndex].text:'';})(),lang:document.documentElement.lang,page:location.pathname,
          referrerHost:ft.ref||'',utmSource:ft.src||'',utm:ft.utm||'',landing:ft.landing||''})
      }).then(function(r){
        if(!r.ok)throw new Error('bad');
        form.reset();status.textContent=okMsg;status.classList.add('ok');
        if(window.gtag)gtag('event','generate_lead',{form:kind});
      }).catch(function(){status.textContent=T.fail;status.classList.add('err');})
        .then(function(){btn.disabled=false;btn.textContent=label;});
    });
  });
})();
