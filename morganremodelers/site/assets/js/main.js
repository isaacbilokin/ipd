(function () {
  var d = document;
  // mobile nav
  var t = d.querySelector('.nav-toggle'), nav = d.getElementById('site-nav');
  if (t && nav) t.addEventListener('click', function () {
    var o = nav.classList.toggle('open');
    t.setAttribute('aria-expanded', o ? 'true' : 'false');
  });

  // reveal on scroll
  var els = d.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });
  window.addEventListener('load', function () { d.documentElement.classList.add('loaded'); });
  setTimeout(function () { d.documentElement.classList.add('loaded'); }, 600);

  // before / after slider
  d.querySelectorAll('.ba').forEach(function (ba) {
    var r = ba.querySelector('input');
    var set = function () { ba.style.setProperty('--pos', r.value + '%'); };
    r.addEventListener('input', set); set();
  });

  // permit checker
  var tool = d.querySelector('[data-permit-tool]');
  if (tool) {
    var res = tool.querySelector('.permit-result'), v = tool.querySelector('[data-verdict]'), w = tool.querySelector('[data-why]');
    var boxes = tool.querySelectorAll('input[type=checkbox]');
    var upd = function () {
      var on = [].filter.call(boxes, function (b) { return b.checked; });
      var need = on.filter(function (b) { return b.dataset.permit === '1'; });
      if (!on.length) { res.dataset.state = 'none'; v.textContent = "Tick what you're planning"; w.textContent = "We'll tell you which items usually need a permit in Phoenix."; return; }
      if (need.length) {
        res.dataset.state = 'yes';
        v.textContent = 'Likely needs a permit';
        w.innerHTML = '';
        var ul = d.createElement('ul');
        need.forEach(function (b) { var li = d.createElement('li'); li.textContent = b.dataset.note; ul.appendChild(li); });
        w.appendChild(d.createTextNode('In Phoenix, these items are on the permit-required list. We handle the paperwork and inspections:'));
        w.appendChild(ul);
      } else {
        res.dataset.state = 'no';
        v.textContent = 'Probably no permit needed';
        w.textContent = "In the City of Phoenix, everything you ticked is on the list of work that doesn't need a building permit. HOA rules may still apply.";
      }
    };
    boxes.forEach(function (b) { b.addEventListener('change', upd); });
  }

  // form sent message
  if (/[?&]sent=1/.test(location.search)) {
    var m = d.querySelector('.sent-msg'); if (m) { m.hidden = false; m.scrollIntoView({ block: 'center' }); }
  }
})();
