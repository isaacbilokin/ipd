(function(){var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();})();
(function(){var c=document.getElementById('mobile-cta');if(!c)return;var s=false;function f(){var v=window.scrollY>300;if(v!==s){c.classList.toggle('visible',v);c.setAttribute('aria-hidden',String(!v));s=v;}}window.addEventListener('scroll',f,{passive:true});f();})();
(function(){document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a||typeof gtag!=='function')return;var h=a.getAttribute('href')||'';if(h.indexOf('tel:')===0)gtag('event','click_to_call');else if(h.indexOf('mailto:')===0)gtag('event','click_email');});})();
(function(){if(document.body.dataset.service&&typeof gtag==='function')gtag('event','view_service_page',{service:document.body.dataset.service});})();
(function(){
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  document.querySelectorAll('form.lead-form').forEach(function(form){
    form.addEventListener('submit',async function(e){
      e.preventDefault();
      if(!form.checkValidity()){form.reportValidity();return;}
      var btn=form.querySelector('button[type="submit"]'),txt=btn?btn.textContent:'';
      if(btn){btn.disabled=true;btn.textContent='Sending...';}
      var data=Object.fromEntries(new FormData(form).entries());
      try{
        var res=await fetch(form.action,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)});
        var r=await res.json();
        if(r.success===true||r.success==='true'){
          if(typeof gtag==='function')gtag('event','generate_lead',{form_id:data.source_page||'lead'});
          var m=document.createElement('div');m.setAttribute('role','status');m.className='lead-form';
          m.innerHTML='<h3 style="color:var(--color-success);margin-bottom:.5rem">Thanks'+(data.name?', '+esc(data.name):'')+'!</h3><p>Isaac will call you on '+esc(data.phone||'the number you gave')+' within 5 minutes.</p>';
          form.replaceWith(m);
        }else throw new Error();
      }catch(err){
        var p=form.querySelector('.form-error');if(p)p.remove();
        p=document.createElement('p');p.className='form-error';p.setAttribute('role','alert');
        p.style.cssText='color:var(--color-error);margin-bottom:1rem;font-weight:600';
        p.textContent='Something went wrong. Please call Isaac on 0468 075 012.';
        form.insertBefore(p,form.querySelector('.form-row'));
        if(btn){btn.disabled=false;btn.textContent=txt;}
      }
    });
  });
})();
