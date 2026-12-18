(function(){var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();})();
(function(){var c=document.getElementById('mobile-cta'),h=document.querySelector('.site-header'),s=null,t=null;function f(){var y=window.scrollY;if(c){var v=y>300;if(v!==s){c.classList.toggle('visible',v);c.setAttribute('aria-hidden',String(!v));s=v;}}if(h){var k=y>40;if(k!==t){h.classList.toggle('scrolled',k);t=k;}}}window.addEventListener('scroll',f,{passive:true});f();})();
(function(){document.querySelectorAll('[data-stagger]').forEach(function(p){Array.prototype.forEach.call(p.children,function(el,i){el.style.setProperty('--i',i);});});
var els=document.querySelectorAll('[data-reveal],.squiggle,.jet-stripe');
if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('is-in','is-drawn');});return;}
var io=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in','is-drawn');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.15});
els.forEach(function(e){io.observe(e);});})();
(function(){document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a||typeof gtag!=='function')return;var h=a.getAttribute('href')||'';if(h.indexOf('tel:')===0)gtag('event','click_to_call');else if(h.indexOf('mailto:')===0)gtag('event','click_email');});})();
(function(){
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  document.querySelectorAll('form.lead-form').forEach(function(form){
    form.addEventListener('submit',async function(e){
      e.preventDefault();
      if(!form.checkValidity()){form.reportValidity();return;}
      var btn=form.querySelector('button[type="submit"]'),txt=btn?btn.innerHTML:'';
      if(btn){btn.disabled=true;btn.textContent='Sending it over...';}
      var data=Object.fromEntries(new FormData(form).entries());
      try{
        var res=await fetch(form.action,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)});
        var r=await res.json();
        if(r.success===true||r.success==='true'){
          if(typeof gtag==='function')gtag('event','generate_lead',{form_id:data.source_page||'lead'});
          var m=document.createElement('div');m.setAttribute('role','status');m.className='form-thanks';
          m.innerHTML='<h3 style="color:var(--success);margin-bottom:.5rem">Cheers'+(data.name?', '+esc(data.name):'')+'!</h3><p>Got it. We\'ll ring you on '+esc(data.phone||'the number you gave')+' soon. If you can, have a couple of photos of the area handy.</p>';
          form.replaceWith(m);
        }else throw new Error();
      }catch(err){
        var p=form.querySelector('.form-error');if(p)p.remove();
        p=document.createElement('p');p.className='form-error';p.setAttribute('role','alert');
        p.style.cssText='color:var(--error);margin-bottom:1rem;font-weight:700';
        var tel=document.querySelector('a[href^="tel:"]');
        p.textContent='Hmm, that didn\'t go through. Please give us a ring'+(tel?' on '+tel.textContent.replace(/[^0-9 ]/g,'').trim():'')+'.';
        form.insertBefore(p,form.firstChild);
        if(btn){btn.disabled=false;btn.innerHTML=txt;}
      }
    });
  });
})();
