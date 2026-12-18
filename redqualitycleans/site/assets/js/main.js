(function () {
  "use strict";
  var d = document, root = d.documentElement;

  // Header shadow + mobile menu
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
      var p = b.parentElement, open = p.classList.toggle("open");
      b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  // Reveal on scroll
  var els = d.querySelectorAll(".rv-up");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add("in"); }); }

  // Hero bubbles
  var bubbleBox = d.querySelector("[data-bubbles]");
  if (bubbleBox && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    for (var i = 0; i < 12; i++) {
      var s = d.createElement("span"), size = 10 + Math.random() * 34;
      s.className = "bubble";
      s.style.cssText = "width:" + size + "px;height:" + size + "px;left:" + (Math.random() * 100) + "%;bottom:" + (-10 - Math.random() * 20) + "%;animation-duration:" + (7 + Math.random() * 8) + "s;animation-delay:" + (Math.random() * 6) + "s";
      bubbleBox.appendChild(s);
    }
  }

  // Room-by-room checklist
  var cl = d.querySelector("[data-checklist]");
  if (cl) {
    var data = JSON.parse(cl.querySelector("script[type='application/json']").textContent);
    var list = cl.querySelector(".cl-list"), room = Object.keys(data)[0], level = 1;
    var names = { 2: "Deep", 3: "Move-out" };
    var count = cl.querySelector("[data-count]");
    var render = function (animate) {
      list.innerHTML = "";
      var on = 0;
      data[room].forEach(function (it) {
        var li = d.createElement("li"), active = it[1] <= level;
        li.textContent = it[0];
        if (!active) li.className = "off";
        else { on++; if (animate && it[1] === level && level > 1) li.className = "new"; }
        if (it[1] > 1) { var t = d.createElement("span"); t.className = "tag"; t.textContent = names[it[1]]; li.appendChild(t); }
        list.appendChild(li);
      });
      if (count) count.textContent = on + " of " + data[room].length + " tasks in this room";
    };
    cl.querySelectorAll(".cl-room").forEach(function (b) {
      b.addEventListener("click", function () {
        cl.querySelectorAll(".cl-room").forEach(function (x) { x.setAttribute("aria-selected", "false"); });
        b.setAttribute("aria-selected", "true"); room = b.dataset.room; render(false);
      });
    });
    cl.querySelectorAll(".cl-level").forEach(function (b) {
      b.addEventListener("click", function () {
        cl.querySelectorAll(".cl-level").forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true"); level = +b.dataset.level; render(true);
      });
    });
    render(false);
  }

  // "Which clean do I need?" picker
  var pk = d.querySelector("[data-picker]");
  if (pk) {
    var qs = pk.querySelectorAll(".pk-q"), bar = pk.querySelector(".pk-progress i"), answers = {}, step = 0;
    var show = function (n) {
      qs.forEach(function (q, i) { q.classList.toggle("on", i === n); });
      bar.style.width = (n / (qs.length - 1)) * 100 + "%";
    };
    var rec = function () {
      var a = answers;
      if (a.space === "rental") return "airbnb-vacation-rental-cleaning";
      if (a.space === "office") return "office-cleaning";
      if (a.state === "reno") return "post-construction-cleaning";
      if (a.state === "moving") return "move-in-move-out-cleaning";
      if (a.state === "months" || a.often === "once") return "deep-cleaning";
      return "recurring-house-cleaning";
    };
    pk.addEventListener("click", function (ev) {
      var b = ev.target.closest(".pk-opt"); if (!b) return;
      answers[b.dataset.k] = b.dataset.v;
      if (b.dataset.k === "space" && (b.dataset.v === "rental" || b.dataset.v === "office")) step = qs.length - 1;
      else step++;
      if (step >= qs.length - 1) {
        var slug = rec(), info = JSON.parse(pk.querySelector("script[type='application/json']").textContent)[slug];
        pk.querySelector("[data-rname]").textContent = info.name;
        pk.querySelector("[data-rshort]").textContent = info.short;
        pk.querySelector("[data-rlink]").href = info.url;
        var sel = d.querySelector("#q-service");
        if (sel) { sel.value = info.name; }
        step = qs.length - 1;
      }
      show(step);
    });
    var reset = pk.querySelector("[data-restart]");
    if (reset) reset.addEventListener("click", function () { answers = {}; step = 0; show(0); });
    show(0);
  }

  // Quote form (FormSubmit AJAX)
  d.querySelectorAll("form[data-quote]").forEach(function (f) {
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var msg = f.querySelector(".form-msg"), btn = f.querySelector("button[type=submit]");
      if (f.querySelector(".hp input") && f.querySelector(".hp input").value) return;
      btn.disabled = true; btn.textContent = "Sending...";
      var body = {}; new FormData(f).forEach(function (v, k) { body[k] = v; });
      fetch(f.action, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(body) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function () {
          msg.className = "form-msg ok"; msg.textContent = "Thank you! We got your request and will get back to you shortly. Need us sooner? Call (786) 998-3085.";
          f.reset(); btn.textContent = "Request sent ✓";
          if (window.gtag) gtag("event", "generate_lead", { form: f.dataset.quote });
        })
        .catch(function () {
          msg.className = "form-msg err"; msg.textContent = "Sorry, that did not go through. Please call or text (786) 998-3085, or email info@redqualitycleans.com.";
          btn.disabled = false; btn.textContent = "Get my free estimate";
        });
    });
  });

  // Track phone clicks
  d.querySelectorAll("a[href^='tel:']").forEach(function (a) {
    a.addEventListener("click", function () { if (window.gtag) gtag("event", "phone_click"); });
  });

  var y = d.querySelector("[data-year]"); if (y) y.textContent = new Date().getFullYear();
  root.classList.add("js");
})();
