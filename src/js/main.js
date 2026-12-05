/* Behaviour of the page: language switching, mobile menu, photo journal. */
(function () {
  "use strict";

  var LANGS = ["kk", "ru", "en"];
  var STORAGE_KEY = "site-lang";

  /* ---------- Language switching ---------- */

  function readSavedLang() {
    try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function saveLang(lang) {
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked: ignore */ }
  }

  function setLang(lang) {
    if (LANGS.indexOf(lang) === -1) lang = "en";
    var dict = I18N[lang];

    document.documentElement.lang = lang;
    document.title = dict["meta.title"];

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      if (dict[key] !== undefined) el.textContent = dict[key];
    });
    [["data-i18n-alt", "alt"], ["data-i18n-aria", "aria-label"], ["data-i18n-content", "content"]]
      .forEach(function (pair) {
        document.querySelectorAll("[" + pair[0] + "]").forEach(function (el) {
          var key = el.getAttribute(pair[0]);
          if (dict[key] !== undefined) el.setAttribute(pair[1], dict[key]);
        });
      });

    document.querySelectorAll("[data-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === lang ? "true" : "false");
    });
    buildRansom();
    saveLang(lang);
  }

  /* ---------- Ransom-note name: every letter on its own paper piece ---------- */

  // Fixed (not random) tilts and case changes, so the name looks the same on every visit.
  var TILTS = [-6, 4, -3, 7, -5, 3, -8, 5, -2, 6];
  var UPPER = [false, true, true, false, true, false, true, true, false, true];

  function buildRansom() {
    var el = document.querySelector(".ransom");
    if (!el) return;
    var word = el.textContent.trim();
    el.setAttribute("aria-label", word);
    el.textContent = "";
    Array.prototype.forEach.call(word, function (ch, i) {
      var s = document.createElement("span");
      s.className = "ransom__l ransom__l--" + (i % 5);
      s.setAttribute("aria-hidden", "true");
      s.style.setProperty("--r", TILTS[i % TILTS.length] + "deg");
      s.style.setProperty("--i", i);
      s.textContent = UPPER[i % UPPER.length] ? ch.toUpperCase() : ch.toLowerCase();
      el.appendChild(s);
    });
  }

  document.querySelectorAll("[data-lang]").forEach(function (btn) {
    btn.addEventListener("click", function () { setLang(btn.getAttribute("data-lang")); });
  });

  // First visit: saved choice, otherwise the browser language, otherwise English.
  var browser = (navigator.language || "en").slice(0, 2).toLowerCase();
  setLang(readSavedLang() || (LANGS.indexOf(browser) !== -1 ? browser : "en"));

  /* ---------- Mobile menu ---------- */

  var menuBtn = document.querySelector("[data-testid='menu']");
  var nav = document.getElementById("site-nav");

  function closeMenu() {
    nav.classList.remove("is-open");
    menuBtn.setAttribute("aria-expanded", "false");
  }
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("is-open");
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  });
  nav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", closeMenu); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });

  /* ---------- Photo journal (3D card stack) ---------- */

  var journal = document.querySelector(".journal");
  if (journal) {
    var cards = Array.prototype.slice.call(journal.querySelectorAll(".journal__card"));
    var current = 0;
    var timer = null;
    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    function render() {
      var n = cards.length;
      cards.forEach(function (card, i) {
        // offset = distance from the current card, wrapped around: -2, -1, 0, 1, 2 ...
        var offset = ((i - current) % n + n) % n;
        if (offset > n / 2) offset -= n;
        card.style.setProperty("--offset", offset);
        card.style.setProperty("--abs", Math.abs(offset));
        card.classList.toggle("is-active", offset === 0);
        card.setAttribute("aria-hidden", offset === 0 ? "false" : "true");
      });
    }
    function go(step) { current = (current + step + cards.length) % cards.length; render(); }
    function start() { if (!reduceMotion && !timer) timer = setInterval(function () { go(1); }, 3500); }
    function stop() { clearInterval(timer); timer = null; }

    journal.querySelector(".journal__prev").addEventListener("click", function () { go(-1); });
    journal.querySelector(".journal__next").addEventListener("click", function () { go(1); });
    cards.forEach(function (card, i) {
      card.addEventListener("click", function () { current = i; render(); });
    });
    journal.addEventListener("mouseenter", stop);
    journal.addEventListener("mouseleave", start);
    journal.addEventListener("focusin", stop);
    journal.addEventListener("focusout", start);

    // Swipe on touch screens
    var startX = null;
    journal.addEventListener("touchstart", function (e) { startX = e.touches[0].clientX; stop(); }, { passive: true });
    journal.addEventListener("touchend", function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 40) go(dx < 0 ? 1 : -1);
      startX = null; start();
    });

    render();
    start();
  }

  /* ---------- Subject flip cards: hover on desktop, tap or Enter/Space anywhere ---------- */

  document.querySelectorAll(".flip").forEach(function (card) {
    card.setAttribute("role", "button");
    card.setAttribute("aria-pressed", "false");
    function toggle() {
      var on = card.classList.toggle("is-flipped");
      card.setAttribute("aria-pressed", on ? "true" : "false");
    }
    card.addEventListener("click", toggle);
    card.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); }
    });
  });

  /* ---------- Reveal sections on scroll ---------- */

  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    document.querySelectorAll(".reveal").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("is-visible"); });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
