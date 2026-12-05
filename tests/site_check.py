"""
Automated checks for the TSIS #01 personal website.

Usage (from the repository root):
    cd tests && npm install && cd ..
    python3 tests/site_check.py                 # tests the local copy in src/ (served on localhost)
    python3 tests/site_check.py https://SITE    # tests the deployed site

Needs: Python 3, Playwright for Python with Chromium (pip install playwright).
Results are printed and saved to tests/results.json; screenshots go to docs/evidence/.
Every test has an id (T-xx) and, where it exists, the acceptance criterion it checks (AC-xx).
"""
import functools, http.server, json, os, re, subprocess, sys, threading, datetime
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
EVID = os.path.join(ROOT, "docs", "evidence")
TOOLS = os.path.join(ROOT, "tests", "node_modules")
CHROME = os.environ.get("CHROME_PATH")          # optional: use an installed Chrome instead of Playwright's
results = []


def record(tid, ac, category, steps, expected, ok, actual, evidence=""):
    results.append({"test_id": tid, "ac_id": ac, "category": category, "steps": steps, "expected": expected,
                    "actual": actual, "result": "PASS" if ok else "FAIL", "evidence": evidence})
    print(f"{tid} {'PASS' if ok else 'FAIL'} - {category}: {actual}")


def serve_local():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8799), functools.partial(Quiet, directory=SRC))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, "http://127.0.0.1:8799/index.html"


def main():
    deployed = len(sys.argv) > 1
    srv, url = (None, sys.argv[1]) if deployed else serve_local()
    tag = "deployed" if deployed else "local"
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1366, "height": 800})
        page = ctx.new_page()
        failed_requests, insecure, console_errors = [], [], []
        page.on("response", lambda r: failed_requests.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        page.on("request", lambda r: insecure.append(r.url) if r.url.startswith("http://") and "127.0.0.1" not in r.url else None)
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        page.goto(url)
        page.wait_for_load_state("networkidle")

        # T-01 / AC-01: Kazakh
        page.click("[data-testid=lang-kk]")
        lang = page.eval_on_selector("html", "e => e.lang")
        text = page.inner_text("main")
        kz_letters = len(re.findall("[ӘәҒғҚқҢңӨөҰұҮүҺһІі]", text))
        english_left = page.inner_text("[data-i18n='about.title']")
        ok = lang == "kk" and kz_letters > 50 and "Hi" not in english_left
        page.screenshot(path=os.path.join(EVID, f"t01-kk-{tag}.png"))
        record("T-01", "AC-01", "language", "Open home and click KK", "All text in Kazakh and html lang=kk",
               ok, f"html lang={lang}; {kz_letters} Kazakh-specific letters on the page; about title '{english_left}'", f"docs/evidence/t01-kk-{tag}.png")

        # T-02 / AC-02: switch to RU and EN
        page.click("[data-testid=lang-ru]")
        ru = (page.eval_on_selector("html", "e => e.lang"), page.title(), page.inner_text("[data-i18n='nav.contact']"))
        page.click("[data-testid=lang-en]")
        en = (page.eval_on_selector("html", "e => e.lang"), page.title(), page.inner_text("[data-i18n='nav.contact']"))
        ok = ru[0] == "ru" and "Каракат" in ru[1] and en[0] == "en" and "Karakat" in en[1] and ru[2] != en[2]
        record("T-02", "AC-02", "language", "From KK click RU, then EN", "Text, title and html lang change each time",
               ok, f"RU: lang={ru[0]}, title='{ru[1]}', nav '{ru[2]}'; EN: lang={en[0]}, title='{en[1]}', nav '{en[2]}'")

        # T-03 / AC-03: education
        edu = page.inner_text("[data-section=education]")
        need = ["Kazakh-British Technical University", "Information Systems", "Zhibek Zholy", "Juz40"]
        missing = [w for w in need if w not in edu]
        record("T-03", "AC-03", "content", "Click Education in the menu and read the cards", "KBTU, the major and previous school are shown",
               not missing, "all present" if not missing else f"missing: {missing}")

        # T-04 / AC-04: subjects as flip cards
        cards = page.query_selector_all("[data-section=subjects] .flip")
        names_ok = all(c.query_selector("h3").inner_text().strip() and c.query_selector(".flip__back p").inner_text().strip() for c in cards)
        cards[0].click()
        flipped = "is-flipped" in (cards[0].get_attribute("class") or "")
        record("T-04", "AC-04", "content", "Open Subjects, check every card, click the first card", "Each subject has a name and a description; a click flips the card",
               len(cards) == 6 and names_ok and flipped, f"{len(cards)} cards, all with name and text: {names_ok}; flipped after click: {flipped}")

        # T-05 / AC-05: project links
        links = page.eval_on_selector_all("[data-section=projects] a", "as => as.map(a => [a.href, a.target, a.rel])")
        ok = len(links) >= 2 and all(h.startswith("https://") and t == "_blank" and "noopener" in r for h, t, r in links)
        record("T-05", "AC-05", "links", "Check every link in Projects", "Public HTTPS pages that open in a new tab",
               ok, "; ".join(h for h, _, _ in links))

        # T-06 / AC-06: contact + privacy, no private data
        contact = page.inner_html("[data-section=contact]")
        whole = page.inner_text("body")
        phone = re.findall(r"\+?7[\s(-]*\d{3}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}", whole)
        ok = "linkedin.com" in contact and "github.com/ka1akat" in contact and "mailto:" in contact and not phone \
            and page.query_selector("[data-section=privacy]") is not None
        record("T-06", "AC-06", "privacy", "Read Contact and the footer", "LinkedIn, GitHub, email and a privacy statement; no phone or address",
               ok, f"links present; phone numbers found: {len(phone)}; privacy block present")

        # T-07 / AC-07: mobile 375 px
        m = browser.new_page(viewport={"width": 375, "height": 740})
        m.goto(url); m.wait_for_load_state("networkidle")
        res = []
        for lg in ["kk", "ru", "en"]:
            m.click(f"[data-testid=lang-{lg}]")
            res.append(m.evaluate("document.documentElement.scrollWidth > window.innerWidth"))
        m.click("[data-testid=menu]")
        menu_open = m.is_visible("#site-nav a[href='#projects']")
        m.screenshot(path=os.path.join(EVID, f"t07-mobile-menu-{tag}.png"))
        record("T-07", "AC-07", "responsive", "Open the site at 375 px in kk/ru/en, tap the menu button", "No horizontal scrolling; menu opens",
               not any(res) and menu_open, f"horizontal scroll kk/ru/en: {res}; menu opened: {menu_open}", f"docs/evidence/t07-mobile-menu-{tag}.png")

        # T-08 / AC-08: language remembered
        page.click("[data-testid=lang-ru]")
        page.reload(); page.wait_for_load_state("networkidle")
        after = page.eval_on_selector("html", "e => e.lang")
        record("T-08", "AC-08", "storage", "Select RU and reload the page", "Page opens in Russian", after == "ru", f"html lang after reload: {after}")
        page.click("[data-testid=lang-en]")

        # T-09 / AC-09: plans
        plans = page.inner_text("[data-section=plans]")
        ok = "internship" in plans.lower() and "China" in plans
        record("T-09", "AC-09", "content", "Read Future plans", "Career and study plans are visible", ok, plans.replace("\n", " ")[:120] + "...")

        # T-10: checker markers and page metadata
        tids = page.eval_on_selector_all("[data-testid]", "es => es.map(e => e.dataset.testid)")
        secs = page.eval_on_selector_all("[data-section]", "es => es.map(e => e.dataset.section)")
        meta = page.evaluate("[!!document.querySelector('meta[charset=utf-8]'), !!document.querySelector('meta[name=viewport]'), document.title]")
        need_s = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
        ok = all(t in tids for t in ["lang-kk", "lang-ru", "lang-en", "menu"]) and all(s in secs for s in need_s) and meta[0] and meta[1] and len(meta[2]) > 10
        record("T-10", "", "checker markers", "Look for data-testid, data-section, charset, viewport and title", "All required markers exist",
               ok, f"testids {tids}; sections {secs}; charset={meta[0]} viewport={meta[1]}")

        # T-11: images have alt text in every language
        no_alt = []
        for lg in ["kk", "ru", "en"]:
            page.click(f"[data-testid=lang-{lg}]")
            no_alt += page.eval_on_selector_all("img", "is => is.filter(i => !i.alt.trim()).map(i => i.src)")
        record("T-11", "", "accessibility", "Check alt of every image in kk/ru/en", "Every image has alt text", not no_alt,
               "all images have alt text" if not no_alt else f"missing: {no_alt}")
        page.click("[data-testid=lang-en]")

        # T-12: accessibility scan with axe-core
        page.add_script_tag(path=os.path.join(TOOLS, "axe-core", "axe.min.js"))
        axe = page.evaluate("axe.run(document, {resultTypes: ['violations']}).then(r => r.violations.map(v => [v.id, v.impact, v.nodes.length]))")
        serious = [v for v in axe if v[1] in ("serious", "critical")]
        record("T-12", "", "accessibility", "Run axe-core 4.10.3 on the page", "No serious or critical violations",
               not serious, f"violations: {axe if axe else 'none'}")

        # T-13: assets and links
        insecure_links = page.eval_on_selector_all("a[href^='http:']", "as => as.map(a => a.href)")
        ok = not failed_requests and not insecure and not insecure_links
        record("T-13", "", "links", "Load the page and record every request; list http:// links", "No 404 or broken assets, no http:// assets or links",
               ok, f"failed requests: {failed_requests or 'none'}; insecure requests: {insecure or 'none'}; http links: {insecure_links or 'none'}")

        # T-14: keyboard navigation
        page.goto(url); page.wait_for_load_state("networkidle")
        focus = []
        for _ in range(12):
            page.keyboard.press("Tab")
            focus.append(page.evaluate("document.activeElement.getAttribute('data-testid') || document.activeElement.textContent.trim().slice(0,20)"))
        ok = "lang-kk" in focus and any("Skip" in f or "Мазмұн" in f or "Перейти" in f for f in focus)
        record("T-14", "", "accessibility", "Press Tab 12 times from the top", "Skip link, menu links and language buttons get focus",
               ok, " > ".join(focus))

        # T-15: JavaScript errors (error handling)
        record("T-15", "", "error handling", "Load the page and switch all languages, watch for script errors", "No JavaScript errors",
               not console_errors, f"errors: {console_errors or 'none'}")

        # T-16: works without localStorage (graceful failure)
        blocked = browser.new_page()
        blocked.add_init_script("Object.defineProperty(window, 'localStorage', {get() { throw new Error('blocked'); }});")
        errs = []
        blocked.on("pageerror", lambda e: errs.append(str(e)))
        blocked.goto(url); blocked.wait_for_load_state("networkidle")
        blocked.click("[data-testid=lang-ru]")
        ok = not errs and blocked.eval_on_selector("html", "e => e.lang") == "ru"
        record("T-16", "", "error handling", "Block localStorage, open the page, click RU", "Site still works, no errors",
               ok, f"html lang={blocked.eval_on_selector('html', 'e => e.lang')}; errors: {errs or 'none'}")

        # T-17: reduced motion
        rm = browser.new_page(reduced_motion="reduce")
        rm.goto(url); rm.wait_for_load_state("networkidle")
        anim = rm.evaluate("getComputedStyle(document.querySelector('.doodle--star')).animationName")
        record("T-17", "", "accessibility", "Open with prefers-reduced-motion: reduce", "Decorative animations are off",
               anim == "none", f"star animation-name: {anim}")

        if deployed:
            record("T-20", "", "deployed", f"Open {url}", "Site opens over HTTPS", url.startswith("https://") and page.url.startswith("https://"), f"final URL {page.url}")
        browser.close()
    if srv:
        srv.shutdown()

    # T-18: HTML validation (html-validate)
    hv = subprocess.run(["node", os.path.join(TOOLS, "html-validate", "bin", "html-validate.mjs"), "--formatter", "text", os.path.join(SRC, "index.html")],
                        capture_output=True, text=True)
    out = (hv.stdout + hv.stderr).strip()
    errors = [l for l in out.splitlines() if " error " in l]
    record("T-18", "", "code quality", "Run html-validate 9.4.1 on src/index.html", "No HTML errors", hv.returncode == 0,
           "no errors" if hv.returncode == 0 else f"{len(errors)} errors: " + " | ".join(errors[:5]))

    # T-19: secrets in the whole git history
    log = subprocess.run(["git", "-C", ROOT, "log", "-p", "--all"], capture_output=True, text=True).stdout
    pattern = re.compile(r"(api[_-]?key|secret|passw(or)?d|token|ftp_?pass)\s*[:=]\s*['\"][^'\"]{6,}", re.I)
    hits = pattern.findall(log)
    record("T-19", "", "security", "Search the full git history for passwords, tokens and keys", "Nothing found", not hits,
           f"{len(hits)} matches" if hits else "no matches")

    stamp = datetime.date.today().isoformat()
    for r in results:
        r["date"] = stamp
    with open(os.path.join(ROOT, "tests", f"results-{tag}.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    fails = [r["test_id"] for r in results if r["result"] == "FAIL"]
    print(f"\n{len(results) - len(fails)}/{len(results)} passed" + (f"; failed: {fails}" if fails else ""))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
