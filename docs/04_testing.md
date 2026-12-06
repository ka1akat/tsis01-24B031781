# Testing, security and quality

All test results are in [tests.csv](tests.csv). Automated tests can be repeated with the commands in the README (`tests/site_check.py`).

## Automated checks

The script `tests/site_check.py` opens the site in a real Chromium-based browser (Google Chrome, driven by Playwright for Python), clicks like a visitor and checks the result. It also runs two standard tools:
- axe-core 4.10.3 - automated accessibility rules (WCAG);
- html-validate 9.4.1 - HTML validation.

The same checks were run against the local copy (`src/` served on localhost) and, after deployment, against the public HTTPS address. The automated script cannot reach InfinityFree from the build environment (the host is blocked there), so the deployed checks (rows `*-web`) were run with the same assertions as a script inside the built-in browser of the Claude desktop app on the live page. Results are saved as JSON in `tests/` and converted to `docs/tests.csv` by `tests/make_tests_csv.py`.

What the automated tests cover:
- three-language switching, `<html lang>`, page title and Kazakh letters (T-01, T-02);
- required content: education, subjects, projects, contact, plans (T-03 to T-06, T-09);
- responsive layout at 375 px in all three languages and the mobile menu (T-07);
- the language remembered after reload (T-08);
- the markers needed by the course checker: `data-testid` buttons, eight `data-section` blocks, charset, viewport and title (T-10);
- alt text of every image in every language (T-11), axe-core scan (T-12), keyboard navigation (T-14), reduced motion (T-17);
- no 404s, no `http://` assets or links (T-13);
- error handling: no JavaScript errors (T-15) and the site still works when browser storage is blocked (T-16);
- HTML validation (T-18) and a search for secrets in the whole git history (T-19).

Browser compatibility: the automated suite runs in Chrome (desktop 1366 px and mobile 375 px viewports). Firefox and WebKit could not be installed in the build environment (downloads blocked), so Safari on macOS and a real phone are covered by the manual tests below.

## Requirements traceability

Every acceptance criterion maps to at least one test:
- AC-01 (Kazakh on every main page) - T-01
- AC-02 (switching to RU / EN) - T-02
- AC-03 (education) - T-03
- AC-04 (subjects with descriptions) - T-04
- AC-05 (project links open public HTTPS pages) - T-05
- AC-06 (contact without private data) - T-06
- AC-07 (375 px without horizontal scrolling, menu) - T-07
- AC-08 (language remembered) - T-08
- AC-09 (career and study plans) - T-09

Non-functional requirements: NFR-01 - T-07; NFR-02 - T-14, manual tests; NFR-03 - T-11, T-12, T-14, T-17; NFR-04 - T-06; NFR-05 - T-13, T-19, deployed HTTPS test; NFR-06 - page weight (see below); NFR-07 - T-15 and the translation completeness check (every key exists in kk, ru and en; checked by a script during development, 0 missing keys).

## Manual user testing

Manual testing with another person (M-01, 6 December 2026): a friend tested the live site on her own iPhone 15 Pro Max in Safari. She switched between the three languages, scrolled through all sections and tapped the subject cards. Everything was readable, but she noticed that the circles on the subject cards lagged and flickered. This became defect D-15 and was fixed the same day. After the fix she opened the site again on the same phone and confirmed that the cards now switch smoothly with no lag (re-check PASS).

## Defects and corrections

All defects below were really found during development; each was fixed and re-tested.

- D-01 Horizontal scrolling at 375 px. Found by the first automated browser check of the first version: the side cards of the 3D photo stack were wider than the screen (page width 426 px instead of 375). Fix: `overflow: hidden` on the journal band. Re-test: T-07 PASS.
- D-02 404 for `/favicon.ico`. Found by the same check (failed request). Fix: own `favicon.svg` linked in `<head>`. Re-test: T-13 PASS.
- D-03 Blurry hero photo on desktop: the 784 px photo was stretched to 1366 px. Found by looking at screenshots. Fix: first a natural-size photo, later the cut-out sticker.
- D-04 A label covered the face on mobile; D-05 white text on a white pill in the dark journal band. Found on screenshots, fixed in CSS.
- D-06 Handwritten notes in the collage were partly hidden behind the photo on mobile. Found on screenshots; narrower notes in the free side areas.
- D-07 On my own laptop the cut-out name covered my head (found by me, Karakat). Fix: the photo always starts below the letters (`height: calc(100% - 300px)`); checked at 1210x650, 1920x1080 and 375x740.
- D-08 In the new About block the photo overlapped the text and the LinkedIn/GitHub buttons had light text on a white background. Found on screenshots; fixed photo height and button colour.
- D-09 html-validate: redundant `role="list"` on two `<ul>` elements. Found by T-18 (first run FAIL). Fix in commit 7b69dcd; re-run PASS.
- D-10 axe-core: `aria-allowed-role` (minor) on six subject cards. Fixed during the agentic review (R-05, commit 877b90f); axe-core now reports 0 violations.
- D-11 The camera-style photo viewer cropped portrait photos so much that I was not visible (found by me). Reverted to the 3D stack (commit 313ecbf).
- D-13 The desktop wireframe SVG was not valid XML: the text "[<-] [->]" contains a raw "<", so the file did not open on GitHub or in the report. Found when building the PDF report (broken image). Fix: the characters are escaped (`&lt;`, `&gt;`); the file now parses as XML.
- D-14 On the live site the security headers were missing (test T-21-web FAIL): the Upload & Unzip tool of the InfinityFree File Manager did not create the hidden `.htaccess` file. Fix: `.htaccess` created in `htdocs` by hand with the same content; re-test PASS - all headers are sent and the site works under the CSP.
- D-15 Found in the manual test M-01: on an iPhone 15 Pro Max (Safari) the circles on the subject cards lagged and flickered. Cause: the cards still used 3D layers (`transform-style: preserve-3d`, `backface-visibility: hidden`) on phones, which Safari repaints while scrolling. Fix: on touch screens and narrow screens the cards are flat 2D layers and only cross-fade. Automated re-test T-04 and T-12 PASS; manual re-check by the same person on the same iPhone PASS.
- D-12 Wrong facts in AI-generated text: major written as Computer Science instead of Information Systems, too much focus on DevOps, a hobby I did not want listed. Found by me when reading the preview; corrected in all three languages.

## HTTPS, input validation, secrets, authentication, failure handling, backup

- HTTPS: the site is served by InfinityFree; free subdomains such as karakat-zhaslan.infinityfree.io are covered by InfinityFree's system-wide certificate; `src/.htaccess` redirects `http://` to `https://`. Every asset is loaded from the same site with a relative path, and all external links use `https://` (T-13).
- Security headers: Content-Security-Policy (only own scripts, styles, fonts and images; no inline scripts), `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy`. Tested locally with the same CSP header: no violations.
- Input validation: the site has no forms and no server code, so there is no user input to validate. The only stored value, the language code read from `localStorage`, is checked against the list kk/ru/en before use, and all texts are inserted with `textContent` (never `innerHTML`), so translated text cannot inject HTML.
- Secrets: the repository is public; no passwords, tokens, FTP data or test logins are stored. T-19 searches the full git history for them: no matches.
- Authentication: none (`has_auth: false`), so there is no login page and no private content on the site.
- Graceful failure: if JavaScript is off, the page still shows the English text and all sections (texts are written into the HTML too); if `localStorage` is blocked, the site works and simply does not remember the language (T-16); if a font fails, system fonts are used (`font-display: swap` and fallbacks).
- Backup: the full source is in the public GitHub repository (every change committed), with a release tag `v1.0`; the hosted copy can be re-uploaded from `src/` at any time.
- Performance (NFR-06): measured in Chrome, the first screen downloads about 600 KB (16 files) and the whole page after scrolling to the end about 1.35 MB (23 files), under the 1.5 MB limit; images are compressed JPEG/WebP and loaded lazily below the first screen, and the browser downloads only the font subsets it needs.
