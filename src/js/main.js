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

  /* ---------- Photo journal: digital camera + film strip ---------- */

  var cam = document.querySelector(".cam");
  if (cam) {
    var frames = Array.prototype.slice.call(cam.querySelectorAll(".film__frame"));
    var camImg = cam.querySelector(".cam__img");
    var count = cam.querySelector(".cam__count");
    var flash = cam.querySelector(".cam__flash");
    var shot = 0;
    var camTimer = null;
    var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    function showShot(i) {
      shot = (i + frames.length) % frames.length;
      var thumb = frames[shot].querySelector("img");
      var key = thumb.getAttribute("data-i18n-alt");
      camImg.src = thumb.getAttribute("src");
      camImg.setAttribute("data-i18n-alt", key);            // so a later language switch keeps the right text
      camImg.alt = I18N[document.documentElement.lang][key] || thumb.alt;
      count.textContent = (shot + 1) + " / " + frames.length;
      frames.forEach(function (f, n) { f.setAttribute("aria-pressed", n === shot ? "true" : "false"); });
      if (!still) { flash.classList.remove("is-on"); void flash.offsetWidth; flash.classList.add("is-on"); }
    }
    function camStart() { if (!still && !camTimer) camTimer = setInterval(function () { showShot(shot + 1); }, 4000); }
    function camStop() { clearInterval(camTimer); camTimer = null; }

    cam.querySelector(".cam__prev").addEventListener("click", function () { showShot(shot - 1); });
    cam.querySelector(".cam__next").addEventListener("click", function () { showShot(shot + 1); });
    frames.forEach(function (f, n) { f.addEventListener("click", function () { showShot(n); }); });
    cam.addEventListener("mouseenter", camStop);
    cam.addEventListener("mouseleave", camStart);
    cam.addEventListener("focusin", camStop);
    cam.addEventListener("focusout", camStart);

    var sx = null;
    var screen = cam.querySelector(".cam__screen");
    screen.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; camStop(); }, { passive: true });
    screen.addEventListener("touchend", function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 40) showShot(shot + (dx < 0 ? 1 : -1));
      sx = null; camStart();
    });

    frames.forEach(function (f, n) { f.setAttribute("aria-pressed", n === 0 ? "true" : "false"); });
    camStart();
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
