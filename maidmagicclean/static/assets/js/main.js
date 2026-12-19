(function () {
  "use strict";
  var d = document, root = d.documentElement;
  root.classList.add("js");
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Header + menu
  var header = d.querySelector(".site-header");
  var onScroll = function () { if (header) header.classList.toggle("scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  var menuBtn = d.querySelector(".menu-btn");
  if (menuBtn) menuBtn.addEventListener("click", function () {
    var open = d.body.classList.toggle("menu-open");
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  });
  d.querySelectorAll(".dd > button").forEach(function (b) {
    b.addEventListener("click", function () {
      var open = b.parentElement.classList.toggle("open");
      b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  // Reveal on scroll
  var els = d.querySelectorAll(".rv");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } });
    }, { rootMargin: "0px 0px -6% 0px" });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add("in"); });

  // Button sparkle burst
  var colors = ["#FFC845", "#22C9A0", "#fff", "#B05CFF"];
  d.querySelectorAll(".btn-magic, .btn-gold").forEach(function (btn) {
    btn.addEventListener("pointerenter", function (ev) {
      if (reduce) return;
      var r = btn.getBoundingClientRect();
      for (var i = 0; i < 8; i++) {
        var s = d.createElement("i"), a = Math.random() * Math.PI * 2, dist = 26 + Math.random() * 30;
        s.className = "burst";
        s.style.left = (ev.clientX - r.left) + "px"; s.style.top = (ev.clientY - r.top) + "px";
        s.style.background = colors[i % colors.length];
        s.style.setProperty("--x", Math.cos(a) * dist + "px"); s.style.setProperty("--y", Math.sin(a) * dist + "px");
        btn.appendChild(s);
        setTimeout(function (n) { n.remove(); }.bind(null, s), 750);
      }
    });
  });

  // Hero: wipe the grime off the window
  var wipe = d.querySelector("[data-wipe]");
  if (wipe) {
    var cv = wipe.querySelector("canvas"), ctx = cv.getContext("2d"), W, H, cleared = 0, total = 0, done = false;
    var size = function () {
      var r = wipe.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = cv.width = Math.round(r.width * dpr); H = cv.height = Math.round(r.height * dpr);
      ctx.globalCompositeOperation = "source-over";
      var g = ctx.createLinearGradient(0, 0, W, H);
      g.addColorStop(0, "rgba(150,130,110,.88)"); g.addColorStop(1, "rgba(120,104,92,.9)");
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      for (var i = 0; i < 260; i++) { // dust specks and smudges
        ctx.fillStyle = "rgba(" + (80 + Math.random() * 60) + "," + (66 + Math.random() * 40) + ",50," + (Math.random() * .35) + ")";
        ctx.beginPath(); ctx.arc(Math.random() * W, Math.random() * H, Math.random() * 18 * dpr, 0, 7); ctx.fill();
      }
      ctx.globalCompositeOperation = "destination-out";
      total = 0; cleared = 0;
    };
    var brush = function (x, y) {
      var dpr = cv.width / wipe.clientWidth, rad = 46 * dpr;
      var g = ctx.createRadialGradient(x * dpr, y * dpr, 0, x * dpr, y * dpr, rad);
      g.addColorStop(0, "rgba(0,0,0,1)"); g.addColorStop(.7, "rgba(0,0,0,.9)"); g.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x * dpr, y * dpr, rad, 0, 7); ctx.fill();
      if (++cleared % 25 === 0) check();
    };
    var check = function () {
      var px = ctx.getImageData(0, 0, W, H).data, left = 0, step = 64;
      for (var i = 3; i < px.length; i += 4 * step) if (px[i] > 60) left++;
      if (left / (px.length / (4 * step)) < .35) finish();
    };
    var finish = function () {
      if (done) return; done = true; wipe.classList.add("done");
      cv.style.transition = "opacity .9s"; cv.style.opacity = "0";
    };
    var last = null;
    var pos = function (ev) { var r = wipe.getBoundingClientRect(); return [ev.clientX - r.left, ev.clientY - r.top]; };
    var stroke = function (p) {
      if (last) { var dx = p[0] - last[0], dy = p[1] - last[1], n = Math.max(1, Math.hypot(dx, dy) / 10);
        for (var i = 1; i <= n; i++) brush(last[0] + dx * i / n, last[1] + dy * i / n); }
      else brush(p[0], p[1]);
      last = p;
    };
    wipe.addEventListener("pointermove", function (ev) { if (done) return; stroke(pos(ev)); spark(ev.clientX, ev.clientY); });
    wipe.addEventListener("pointerleave", function () { last = null; });
    wipe.addEventListener("pointerdown", function (ev) { last = null; stroke(pos(ev)); });
    size();
    window.addEventListener("resize", function () { if (!done) size(); });
    // Auto wand sweep so the scene is clean even if nobody touches it
    if (reduce) finish();
    else {
      var t0 = null, path = function (t) { var w = wipe.clientWidth, h = wipe.clientHeight;
        return [w * (.1 + .8 * t), h * (.35 + .25 * Math.sin(t * Math.PI * 3))]; };
      var anim = function (ts) {
        if (done) return; if (!t0) t0 = ts; var t = (ts - t0) / 1400;
        if (t <= 1) { stroke(path(t)); requestAnimationFrame(anim); } else { last = null; setTimeout(function () { if (!done) finish(); }, 2500); }
      };
      setTimeout(function () { requestAnimationFrame(anim); }, 700);
    }
  }
  var lastSpark = 0;
  function spark(x, y) {
    if (reduce) return; var now = Date.now(); if (now - lastSpark < 40) return; lastSpark = now;
    var s = d.createElement("i"); s.className = "spark-dot"; s.style.left = x + "px"; s.style.top = y + "px";
    d.body.appendChild(s); setTimeout(function () { s.remove(); }, 800);
  }

  // Region tabs
  var tabs = d.querySelectorAll("[data-tab]");
  tabs.forEach(function (t) {
    t.addEventListener("click", function () {
      tabs.forEach(function (o) { o.setAttribute("aria-selected", o === t ? "true" : "false"); });
      d.querySelectorAll("[data-panel]").forEach(function (p) {
        var on = p.getAttribute("data-panel") === t.getAttribute("data-tab");
        p.hidden = !on;
        if (on) p.querySelectorAll(".area-grid li").forEach(function (li, i) { li.style.setProperty("--i", i); li.style.animation = "none"; li.offsetWidth; li.style.animation = ""; });
      });
    });
  });

  // Steppers
  d.querySelectorAll("[data-stepper]").forEach(function (st) {
    var out = st.querySelector("output"), inp = st.querySelector("input");
    st.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        var v = Math.min(8, Math.max(0, parseInt(inp.value, 10) + parseInt(b.getAttribute("data-d"), 10)));
        inp.value = v; out.textContent = v === 8 ? "8+" : v;
      });
    });
  });

  // Quote form (AJAX via FormSubmit)
  d.querySelectorAll("[data-quote]").forEach(function (f) {
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var status = f.querySelector(".q-status"), btn = f.querySelector("button[type=submit]");
      btn.disabled = true; status.className = "q-status"; status.textContent = "Sending...";
      var fd = new FormData(f), adds = fd.getAll("Add-ons");
      fd.delete("Add-ons"); if (adds.length) fd.append("Add-ons", adds.join(", "));
      fetch(f.action, { method: "POST", body: fd, headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
        .then(function () { status.className = "q-status ok"; status.textContent = "Thank you! We'll be in touch shortly with your price."; f.reset(); })
        .catch(function () { status.className = "q-status err"; status.innerHTML = 'Something went wrong. Please call or text <a href="tel:+13476200803">(347) 620-0803</a>.'; })
        .finally(function () { btn.disabled = false; });
    });
  });
})();
