/* Café 40 — rolagem cinematográfica (GSAP + ScrollTrigger).
   Sem GSAP, sem JS ou com movimento reduzido, o site fica no estado estático completo. */
(function () {
  "use strict";
  if (!window.gsap || !window.ScrollTrigger) return;
  var gsap = window.gsap;
  var ScrollTrigger = window.ScrollTrigger;
  gsap.registerPlugin(ScrollTrigger);

  var headerEl = document.querySelector(".site-header");
  function headerH() { return headerEl ? headerEl.offsetHeight : 0; }

  /* ---------- Pó moído: partículas geradas uma vez ---------- */
  var groundsG = document.querySelector(".ex-grounds");
  var grounds = [];
  var scatter = [];
  if (groundsG) {
    var seed = 40;
    var rnd = function () { // pseudoaleatório determinístico: mesma cena em toda visita
      seed = (seed * 16807) % 2147483647;
      return (seed - 1) / 2147483646;
    };
    var colors = ["#3A2316", "#5A3519", "#4A2C17", "#6B3E1E"];
    for (var i = 0; i < 44; i++) {
      var c = document.createElementNS("http://www.w3.org/2000/svg", "circle");
      c.setAttribute("cx", "200");
      c.setAttribute("cy", "200");
      c.setAttribute("r", (2.5 + rnd() * 4.5).toFixed(1));
      c.setAttribute("fill", colors[i % colors.length]);
      c.setAttribute("opacity", "0");
      groundsG.appendChild(c);
      grounds.push(c);
      var a = rnd() * Math.PI * 2;
      var r = 55 + rnd() * 120;
      scatter.push({ x: Math.cos(a) * r, y: Math.sin(a) * r * 0.85, gx: (rnd() - 0.5) * 70 });
    }
  }

  var mm = gsap.matchMedia();
  mm.add({
    motion: "(prefers-reduced-motion: no-preference)",
    desktop: "(min-width: 1024px)"
  }, function (ctx) {
    if (!ctx.conditions.motion) return; // movimento reduzido: tudo estático (nível 1 removido)
    var desktop = ctx.conditions.desktop;
    var cleanups = [];

    /* ---------- 1. Hero: o "4" sai, a xícara gira como café sendo mexido ---------- */
    if (document.querySelector(".hero")) {
      gsap.timeline({
        defaults: { ease: "none" },
        scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: 0.6 }
      })
        .to(".hm-four", { xPercent: -45, yPercent: 8, rotation: -8 }, 0)
        .to(".hm-cup", { rotation: 200, xPercent: 18, scale: 1.18 }, 0)
        .to(".hero-copy", { y: -90 }, 0);
    }

    /* ---------- 2. Do grão à xícara (cena fixada) ---------- */
    var sec = document.querySelector(".extracao");
    if (sec) {
      sec.classList.add("is-motion");
      cleanups.push(function () { sec.classList.remove("is-motion"); sec.style.removeProperty("--etapas-h"); });

      var etapas = gsap.utils.toArray(".etapa");
      var bars = gsap.utils.toArray(".ex-progress span");
      var measure = function () {
        var max = 0;
        etapas.forEach(function (e) { max = Math.max(max, e.offsetHeight); });
        sec.style.setProperty("--etapas-h", max + "px");
      };
      measure();
      ScrollTrigger.addEventListener("refreshInit", measure);
      cleanups.push(function () { ScrollTrigger.removeEventListener("refreshInit", measure); });

      var C = "200 200";
      gsap.set(etapas.slice(1), { autoAlpha: 0, y: 24 });
      gsap.set(".ex-bean", { opacity: 1, scale: 0.8, rotation: -18, svgOrigin: C });
      gsap.set(".ex-bean-body", { attr: { fill: "#9CAA6E" } });
      gsap.set(".ex-bean-crease", { attr: { stroke: "#6E7B48" } });
      gsap.set(".ex-machine", { opacity: 0, y: -40 });
      gsap.set(".ex-stream", { opacity: 1, scaleY: 0, transformOrigin: "50% 0%" });
      gsap.set(".ex-cup", { opacity: 0, y: 70 });
      gsap.set(".ex-liquid", { scaleY: 0, transformOrigin: "50% 100%" });
      gsap.set(".ex-crema", { opacity: 0 });
      gsap.set(".ex-glow", { scale: 0.6, opacity: 0.5, svgOrigin: C });
      gsap.set(".ex-orbit-dot", { opacity: 1 });
      gsap.set(grounds, { opacity: 0, x: 0, y: 0, scale: 1 });

      var meterValue = sec.querySelector("[data-meter-value]");
      var meterUnit = sec.querySelector("[data-meter-unit]");
      var meterLabel = sec.querySelector("[data-meter-label]");
      var last = "";
      var writeMeter = function (t) {
        var v, u, l;
        if (t < 1) { v = 25; u = "°C"; l = "temperatura do grão cru"; }
        else if (t < 2) { v = Math.round(25 + 180 * (t - 1)); u = "°C"; l = "temperatura da torra"; }
        else if (t < 3) { v = Math.round(18 * Math.min(1, (t - 2) / 0.8)); u = "g"; l = "dose moída na hora"; }
        else { v = Math.round(28 * Math.min(1, (t - 3) / 0.85)); u = "s"; l = "de extração: 18 g de café viram 36 g de espresso"; }
        var key = v + u + l;
        if (key === last) return;
        last = key;
        meterValue.textContent = String(v);
        meterUnit.textContent = " " + u;
        meterLabel.textContent = l;
      };

      var tl = gsap.timeline({
        defaults: { ease: "none" },
        onUpdate: function () { writeMeter(tl.time()); },
        scrollTrigger: {
          trigger: sec,
          pin: true,
          start: function () { return "top " + headerH(); },
          end: function () { return "+=" + Math.round(window.innerHeight * (desktop ? 3.2 : 2.6)); },
          scrub: 0.8,
          invalidateOnRefresh: true
        }
      });

      // órbita contínua durante toda a cena
      tl.to(".ex-orbit", { rotation: 180, svgOrigin: C, duration: 4 }, 0)
        .to(".ex-orbit-dot", { rotation: 540, svgOrigin: C, duration: 4 }, 0);

      // 1 — grão cru
      tl.to(".ex-bean", { scale: 0.92, rotation: -6, svgOrigin: C, duration: 1 }, 0);

      // 2 — torra: verde → dourado → marrom → torra escura; o grão cresce e esquenta
      tl.to(".ex-bean-body", { attr: { fill: "#C9A15A" }, duration: 0.35 }, 1)
        .to(".ex-bean-body", { attr: { fill: "#7A4A26" }, duration: 0.35 }, 1.35)
        .to(".ex-bean-body", { attr: { fill: "#3A2316" }, duration: 0.3 }, 1.7)
        .to(".ex-bean-crease", { attr: { stroke: "#1E120B" }, duration: 1 }, 1)
        .to(".ex-bean", { scale: 1.14, rotation: 24, svgOrigin: C, duration: 1 }, 1)
        .to(".ex-glow", { scale: 1.08, opacity: 1, svgOrigin: C, duration: 1 }, 1);

      // 3 — moagem: o grão some, o pó explode e é puxado para a máquina
      tl.to(".ex-bean", { scale: 0.3, opacity: 0, svgOrigin: C, duration: 0.35, ease: "power2.in" }, 2)
        .to(grounds, { opacity: 1, duration: 0.08 }, 2.15)
        .to(grounds, {
          x: function (i) { return scatter[i].x; },
          y: function (i) { return scatter[i].y; },
          duration: 0.45, ease: "power2.out", stagger: { each: 0.004, from: "center" }
        }, 2.15)
        .to(".ex-machine", { opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }, 2.5)
        .to(grounds, {
          x: function (i) { return scatter[i].gx; },
          y: -140, scale: 0.4, opacity: 0,
          duration: 0.35, ease: "power2.in", stagger: { each: 0.003 }
        }, 2.65)
        .to(".ex-glow", { scale: 0.8, opacity: 0.6, svgOrigin: C, duration: 0.5 }, 2.5);

      // 4 — extração: a xícara chega, o espresso escorre, a crema se forma
      tl.to(".ex-cup", { opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }, 3)
        .to(".ex-stream", { scaleY: 1, duration: 0.2 }, 3.15)
        .to(".ex-liquid", { scaleY: 1, duration: 0.55 }, 3.3)
        .to(".ex-crema", { opacity: 1, duration: 0.2 }, 3.7)
        .to(".ex-stream", { opacity: 0, duration: 0.1 }, 3.88)
        .to(".ex-glow", { scale: 1.12, opacity: 1, svgOrigin: C, duration: 0.5 }, 3.4);

      // texto: troca de etapa + barras de progresso
      etapas.forEach(function (e, i) {
        if (i === 0) return;
        tl.to(etapas[i - 1], { autoAlpha: 0, y: -24, duration: 0.14 }, i - 0.1)
          .to(e, { autoAlpha: 1, y: 0, duration: 0.14 }, i - 0.02);
      });
      bars.forEach(function (b, i) { tl.fromTo(b, { "--p": 0 }, { "--p": 1, duration: 1 }, i); });
      writeMeter(0);
    }

    /* ---------- 3. Grãos: trilha horizontal (só desktop) ---------- */
    var graos = document.querySelector(".graos");
    if (graos && desktop) {
      graos.classList.add("is-motion");
      cleanups.push(function () { graos.classList.remove("is-motion"); });
      var track = graos.querySelector(".graos-track");
      var pinEl = graos.querySelector(".graos-pin");
      var dist = function () { return Math.max(0, track.scrollWidth - pinEl.clientWidth); };
      var hTween = gsap.to(track, {
        x: function () { return -dist(); },
        ease: "none", // obrigatório com containerAnimation
        scrollTrigger: {
          trigger: pinEl,
          pin: true,
          start: function () { return "top " + headerH(); },
          end: function () { return "+=" + dist(); },
          scrub: 0.6,
          invalidateOnRefresh: true
        }
      });
      gsap.utils.toArray(".graos .label").forEach(function (label, i) {
        gsap.fromTo(label, { rotation: i % 2 ? -7 : 7, y: 60 }, {
          rotation: 0, y: 0, ease: "none",
          scrollTrigger: { trigger: label, containerAnimation: hTween, start: "left right", end: "center 60%", scrub: true }
        });
      });
    }

    /* ---------- 4. Visite: o pino cai no mapa ---------- */
    if (document.querySelector(".map-pin")) {
      var pinTl = gsap.timeline({
        scrollTrigger: { trigger: ".mapa", start: "top 75%", toggleActions: "play none none reverse" }
      });
      pinTl.from(".map-pin", { y: -160, opacity: 0, duration: 0.9, ease: "bounce.out" }, 0)
        .from(".map-shadow", { scale: 0, svgOrigin: "284 218", duration: 0.9, ease: "bounce.out" }, 0);
    }

    /* ---------- 5. Rodapé: a marca sobe no fim da página ---------- */
    if (document.querySelector(".footer-mark")) {
      gsap.fromTo(".footer-mark", { yPercent: 60 }, {
        yPercent: 0, ease: "none",
        scrollTrigger: { trigger: ".footer-mark-wrap", start: "top bottom", end: "bottom bottom", scrub: true }
      });
    }

    return function () { cleanups.forEach(function (fn) { fn(); }); };
  });

  /* Recalcular posições quando o layout muda (fontes, troca de aba, mensagens do formulário) */
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { ScrollTrigger.refresh(); });
  var refreshTimer;
  document.addEventListener("cafe:layout", function () {
    clearTimeout(refreshTimer);
    refreshTimer = setTimeout(function () { ScrollTrigger.refresh(); }, 120);
  });
})();
