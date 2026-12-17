(function(){
  var t=document.querySelector('.nav-toggle'),n=document.getElementById('nav');
  if(t&&n)t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)});
  document.querySelectorAll('[data-year]').forEach(function(e){e.textContent=new Date().getFullYear()});
  function ev(name,p){if(window.gtag)gtag('event',name,p||{})}
  document.querySelectorAll('[data-ev]').forEach(function(a){a.addEventListener('click',function(){ev(a.dataset.ev)})});
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    document.querySelectorAll('.card,.post-card,.panel,.steps li,.hero-stats li').forEach(function(el){el.classList.add('reveal');io.observe(el)});
  }
  document.querySelectorAll('[data-form]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();var m=f.querySelector('.form-msg'),b=f.querySelector('button');b.disabled=true;m.textContent='Sending...';
      fetch(f.action,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)})
        .then(function(r){return r.json()}).then(function(d){
          if(d.success==='true'||d.success===true){m.textContent='Thanks. We will be in touch shortly with a quote.';f.reset();ev('generate_lead')}
          else throw 0;
        }).catch(function(){m.textContent='Something went wrong. Please email us instead.'}).finally(function(){b.disabled=false});
    });
  });
})();
