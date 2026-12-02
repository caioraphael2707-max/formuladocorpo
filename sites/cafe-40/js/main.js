/* Café 40 — interações. Sem dependências. */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  function layoutChanged() { document.dispatchEvent(new CustomEvent("cafe:layout")); }

  /* ---------- Armazenamento seguro ---------- */
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* segue sem salvar */ } }
  };

  /* ---------- Toast ---------- */
  var toast = document.querySelector(".toast");
  var toastTimer;
  function showToast(msg) {
    if (!toast) return;
    clearTimeout(toastTimer);
    toast.textContent = msg;
    // força reflow para reiniciar a transição quando já está visível
    void toast.offsetWidth;
    toast.classList.add("is-visible");
    toastTimer = setTimeout(hideToast, 5000);
  }
  function hideToast() {
    if (!toast) return;
    toast.classList.remove("is-visible");
    setTimeout(function () { if (!toast.classList.contains("is-visible")) toast.textContent = ""; }, 300);
  }

  /* ---------- Menu mobile ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("menu-principal");
  function setMenu(open) {
    if (!toggle || !nav) return;
    toggle.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("is-open", open);
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      setMenu(toggle.getAttribute("aria-expanded") !== "true");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggle.focus();
      }
    });
    document.addEventListener("click", function (e) {
      if (toggle.getAttribute("aria-expanded") === "true" && !e.target.closest(".site-header")) setMenu(false);
    });
    window.matchMedia("(min-width: 768px)").addEventListener("change", function (mq) {
      if (mq.matches) setMenu(false);
    });
  }

  /* ---------- Horário: aberto agora? (fuso de São Paulo) ---------- */
  // Horário de exemplo. Dia da semana: 0 = domingo.
  var HOURS = {
    0: null,
    1: [7, 19], 2: [7, 19], 3: [7, 19], 4: [7, 19], 5: [7, 19],
    6: [8, 16]
  };
  var DAY_NAMES = ["domingo", "segunda", "terça", "quarta", "quinta", "sexta", "sábado"];

  function nowInSaoPaulo() {
    var parts = new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Sao_Paulo", weekday: "short", hour: "numeric", minute: "numeric", hourCycle: "h23"
    }).formatToParts(new Date());
    var map = {};
    parts.forEach(function (p) { map[p.type] = p.value; });
    var wd = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(map.weekday);
    return { day: wd, minutes: parseInt(map.hour, 10) * 60 + parseInt(map.minute, 10) };
  }

  function nextOpening(day, minutes) {
    for (var i = 0; i < 8; i++) {
      var d = (day + i) % 7;
      var h = HOURS[d];
      if (!h) continue;
      if (i === 0 && minutes >= h[0] * 60) continue;
      var when = i === 0 ? "hoje" : i === 1 ? "amanhã" : DAY_NAMES[d];
      return when + " às " + h[0] + "h";
    }
    return "";
  }

  function updateStatus() {
    var el = document.querySelector("[data-open-status]");
    var text = el && el.querySelector("[data-open-text]");
    if (!el || !text) return;
    var n = nowInSaoPaulo();
    if (n.day < 0 || isNaN(n.minutes)) return; // mantém o texto estático
    var h = HOURS[n.day];
    var open = !!h && n.minutes >= h[0] * 60 && n.minutes < h[1] * 60;
    el.classList.toggle("is-open", open);
    el.classList.toggle("is-closed", !open);
    text.textContent = open
      ? "Aberto agora, fecha às " + h[1] + "h"
      : "Fechado agora, abre " + nextOpening(n.day, n.minutes);

    document.querySelectorAll(".horarios tr[data-days]").forEach(function (tr) {
      var days = tr.getAttribute("data-days").split(",").map(Number);
      tr.classList.toggle("is-today", days.indexOf(n.day) !== -1);
    });
  }
  updateStatus();
  setInterval(updateStatus, 60 * 1000);

  /* ---------- Abas do cardápio ---------- */
  document.querySelectorAll("[data-tabs]").forEach(function (root) {
    var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
    var indicator = root.querySelector(".tab-indicator");

    function moveIndicator(tab) {
      if (!indicator || !tab) return;
      indicator.style.setProperty("--x", tab.offsetLeft + "px");
      indicator.style.setProperty("--w", tab.offsetWidth);
    }

    function select(tab, focus, updateUrl) {
      tabs.forEach(function (t) {
        var selected = t === tab;
        t.setAttribute("aria-selected", String(selected));
        t.tabIndex = selected ? 0 : -1;
        var panel = document.getElementById(t.getAttribute("aria-controls"));
        if (!panel) return;
        if (selected) {
          var wasHidden = panel.hidden;
          panel.hidden = false;
          if (wasHidden && !reduceMotion.matches) {
            panel.classList.remove("is-entering");
            void panel.offsetWidth;
            panel.classList.add("is-entering");
          }
        } else {
          panel.hidden = true;
        }
      });
      moveIndicator(tab);
      layoutChanged();
      if (focus) tab.focus();
      if (updateUrl) {
        try {
          var url = new URL(window.location.href);
          url.searchParams.set("cardapio", tab.id.replace("tab-", ""));
          history.replaceState(null, "", url);
        } catch (err) { /* sem URL API: ignora */ }
      }
      tab.scrollIntoView({ block: "nearest", inline: "nearest", behavior: reduceMotion.matches ? "auto" : "smooth" });
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function () { select(tab, false, true); });
      tab.addEventListener("keydown", function (e) {
        var next = null;
        if (e.key === "ArrowRight") next = tabs[(i + 1) % tabs.length];
        else if (e.key === "ArrowLeft") next = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (e.key === "Home") next = tabs[0];
        else if (e.key === "End") next = tabs[tabs.length - 1];
        if (next) { e.preventDefault(); select(next, true, true); }
      });
    });

    root.querySelectorAll(".tabpanel").forEach(function (p) { p.addEventListener("animationend", function () { p.classList.remove("is-entering"); }); });

    var initial = tabs.filter(function (t) { return t.getAttribute("aria-selected") === "true"; })[0] || tabs[0];
    try {
      var fromUrl = new URLSearchParams(window.location.search).get("cardapio");
      var match = fromUrl && document.getElementById("tab-" + fromUrl);
      if (match && tabs.indexOf(match) !== -1) initial = match;
    } catch (err) { /* ignora */ }
    tabs.forEach(function (t) {
      t.setAttribute("aria-selected", String(t === initial));
      t.tabIndex = t === initial ? 0 : -1;
    });
    // estado inicial sem rolar a página
    tabs.forEach(function (t) {
      var panel = document.getElementById(t.getAttribute("aria-controls"));
      if (panel) panel.hidden = t !== initial;
    });
    moveIndicator(initial);
    // posiciona sem animar no carregamento; só anima nas trocas do usuário
    requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.add("is-ready"); }); });
    var resizeFrame = 0;
    window.addEventListener("resize", function () {
      cancelAnimationFrame(resizeFrame);
      resizeFrame = requestAnimationFrame(function () {
        moveIndicator(tabs.filter(function (t) { return t.getAttribute("aria-selected") === "true"; })[0]);
      });
    });
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(function () { moveIndicator(tabs.filter(function (t) { return t.getAttribute("aria-selected") === "true"; })[0]); });
    }
  });

  /* ---------- Calculadora do coado ---------- */
  var calc = document.querySelector("[data-calc]");
  if (calc) {
    var range = calc.querySelector('input[type="range"]');
    var outGrams = calc.querySelector("[data-calc-grams]");
    var outWater = calc.querySelector("[data-calc-water]");
    var outYield = calc.querySelector("[data-calc-yield]");
    var water = calc.querySelector(".calc-water");
    var RATIO = 16;
    var fmt = new Intl.NumberFormat("pt-BR");
    function updateCalc() {
      var g = parseInt(range.value, 10);
      var ml = g * RATIO;
      var cup = ml - g * 2; // o pó retém cerca de 2 ml de água por grama
      outGrams.textContent = g + " g";
      outWater.textContent = fmt.format(ml) + " ml";
      outYield.textContent = fmt.format(cup) + " ml";
      range.setAttribute("aria-valuetext", g + " gramas de café, " + ml + " mililitros de água");
      if (water) {
        var min = parseInt(range.min, 10), max = parseInt(range.max, 10);
        var level = 0.25 + 0.7 * (g - min) / (max - min);
        water.style.transform = "scaleY(" + level.toFixed(3) + ")";
      }
    }
    range.addEventListener("input", updateCalc);
    updateCalc();
  }

  /* ---------- Formulário: aviso de grão novo ---------- */
  var form = document.getElementById("form-aviso");
  if (form) {
    var email = form.querySelector("#aviso-email");
    var consent = form.querySelector("#aviso-consentimento");
    var status = form.querySelector(".form-status");
    var submit = form.querySelector('button[type="submit"]');
    var sending = false;

    function setError(input, msg) {
      var err = document.getElementById(input.getAttribute("aria-describedby"));
      if (msg) {
        input.setAttribute("aria-invalid", "true");
        err.textContent = msg;
        if (err.hidden) { err.hidden = false; layoutChanged(); }
      } else {
        input.removeAttribute("aria-invalid");
        err.textContent = "";
        if (!err.hidden) { err.hidden = true; layoutChanged(); }
      }
    }
    function validateEmail() {
      var v = email.value.trim();
      if (!v) { setError(email, "Digite seu e-mail para receber o aviso."); return false; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { setError(email, "Confira o e-mail: falta algo como “nome@exemplo.com”."); return false; }
      setError(email, null); return true;
    }
    function validateConsent() {
      if (!consent.checked) { setError(consent, "Marque esta opção para autorizar o envio do aviso."); return false; }
      setError(consent, null); return true;
    }
    email.addEventListener("blur", function () { if (email.value) validateEmail(); });
    email.addEventListener("input", function () { if (email.getAttribute("aria-invalid")) validateEmail(); });
    consent.addEventListener("change", function () { if (consent.getAttribute("aria-invalid")) validateConsent(); });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (sending) return;
      status.textContent = "";
      status.classList.remove("is-success");
      var okEmail = validateEmail();
      var okConsent = validateConsent();
      if (!okEmail) { email.focus(); return; }
      if (!okConsent) { consent.focus(); return; }

      sending = true;
      submit.setAttribute("aria-disabled", "true");
      submit.textContent = "Enviando…";
      // Demonstração: nenhum dado sai do navegador.
      setTimeout(function () {
        sending = false;
        submit.removeAttribute("aria-disabled");
        submit.textContent = "Quero o aviso";
        form.reset();
        status.classList.add("is-success");
        layoutChanged();
        status.textContent = "Pronto! Na versão real, o aviso chegaria nesse e-mail. Nesta demonstração nada foi enviado nem guardado.";
      }, 800);
    });
  }

  /* ---------- Janelas (políticas) ---------- */
  document.addEventListener("click", function (e) {
    var opener = e.target.closest("[data-dialog]");
    if (opener) {
      var dlg = document.getElementById(opener.getAttribute("data-dialog"));
      if (dlg && typeof dlg.showModal === "function") { dlg.showModal(); }
      return;
    }
    var closer = e.target.closest("[data-close]");
    if (closer) { closer.closest("dialog").close(); return; }
    // clique no fundo fecha
    if (e.target instanceof HTMLDialogElement && e.target.open) {
      var r = e.target.getBoundingClientRect();
      var inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
      if (!inside) e.target.close();
    }
  });

  /* ---------- Links de demonstração ---------- */
  var DEMO_MSG = {
    whatsapp: "Demonstração: no site real, este botão abre o WhatsApp do café com uma mensagem pronta.",
    rotas: "Demonstração: no site real, este botão abre as rotas até o café no Google Maps.",
    email: "Demonstração: no site real, este link abre o e-mail do café.",
    instagram: "Demonstração: no site real, este link abre o Instagram do café."
  };
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-demo]");
    if (!b) return;
    showToast(DEMO_MSG[b.getAttribute("data-demo")] || "Demonstração.");
  });

  /* ---------- Cookies ---------- */
  var banner = document.getElementById("cookie-banner");
  var COOKIE_KEY = "cafe40-cookies";
  function showBanner() { if (banner) banner.hidden = false; }
  if (banner && !store.get(COOKIE_KEY)) showBanner();
  document.addEventListener("click", function (e) {
    var choice = e.target.closest("[data-cookie-choice]");
    if (choice) {
      store.set(COOKIE_KEY, choice.getAttribute("data-cookie-choice"));
      banner.hidden = true;
      showToast(choice.getAttribute("data-cookie-choice") === "todos"
        ? "Preferência salva: todos os cookies."
        : "Preferência salva: só os essenciais.");
      return;
    }
    if (e.target.closest("[data-cookie-prefs]")) {
      showBanner();
      var first = banner.querySelector("button[data-cookie-choice]");
      if (first) first.focus();
    }
  });

  /* ---------- Ano no rodapé ---------- */
  var y = document.querySelector("[data-year]");
  if (y) y.textContent = String(new Date().getFullYear());
})();
