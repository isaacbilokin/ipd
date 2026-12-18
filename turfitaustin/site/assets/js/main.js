(function(){
  var d=document;
  window.addEventListener('load',function(){d.body.classList.add('loaded')});
  setTimeout(function(){d.body.classList.add('loaded')},600);
  // mobile nav
  var t=d.querySelector('.nav-toggle');
  if(t)t.addEventListener('click',function(){var o=d.body.classList.toggle('nav-open');t.setAttribute('aria-expanded',o)});
  // reveal on scroll
  var els=d.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el){io.observe(el)});
  }else{els.forEach(function(el){el.classList.add('in')})}
  // before/after slider
  d.querySelectorAll('.ba').forEach(function(ba){
    var r=ba.querySelector('input');
    r.addEventListener('input',function(){ba.style.setProperty('--pos',r.value+'%')});
  });
  // water calculator
  d.querySelectorAll('[data-calc]').forEach(function(c){
    function v(n){return parseFloat(c.querySelector('[data-in="'+n+'"]').value)}
    function o(n,t){c.querySelector('[data-out="'+n+'"]').textContent=t}
    function run(){
      var s=v('sqft'),i=v('inch'),w=v('weeks');
      o('sqft',s.toLocaleString());o('inch',i.toFixed(2).replace(/0$/,''));o('weeks',w);
      o('gal',(Math.round(s*i*0.623*w/100)*100).toLocaleString());
    }
    c.addEventListener('input',run);run();
  });
  // form thank-you
  if(/[?&]sent=1/.test(location.search)){var m=d.querySelector('.sent-msg');if(m)m.hidden=false}
})();
