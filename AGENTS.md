# Agent instructions

Instructions for any AI coding assistant working on this repository.

## Scope

- A static personal website in `src/` (HTML, CSS, vanilla JavaScript). No frameworks, no build step, no server code, no database, no login.
- Content is about Karakat Zhaslan only. Use only facts she confirmed; never invent achievements, grades, numbers or quotes.
- Three languages are required: Kazakh (`kk`), Russian (`ru`), English (`en`).

## Commands

- Preview: `cd src && python3 -m http.server 8000`
- Tests: `cd tests && npm install && cd .. && python3 tests/site_check.py` (all tests must pass before a commit)
- Tests on the live site: `python3 tests/site_check.py https://karakat-zhaslan.infinityfree.io`
- Rebuild the test table: `python3 tests/make_tests_csv.py`

## Conventions

- Every visible text lives in `src/js/i18n.js`. Add a key to all three language blocks at once and put the English text in `index.html` as the default (`data-i18n="key"`). Attributes use `data-i18n-alt`, `data-i18n-aria`, `data-i18n-content`.
- Insert text only with `textContent`, never `innerHTML`.
- Keep the checker markers unchanged: `data-testid="lang-kk|lang-ru|lang-en|menu"` and `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- Colours: light blue and brown (CSS variables in `:root`). Fonts are self-hosted; any new font must contain the Kazakh letters ӘҒҚҢӨҰҮҺІ (check with fontTools) and be listed in `LICENSES.md`.
- Images: compressed JPEG/WebP saved without EXIF, every `<img>` has alt text in three languages, below-the-fold images use `loading="lazy"`.
- No inline scripts or inline `style` attributes (the Content-Security-Policy in `src/.htaccess` forbids them).
- Animations must stop under `prefers-reduced-motion: reduce`.
- Use a plain hyphen (-) in texts, not the long dash.
- Small commits with meaningful messages; never commit secrets, passwords, FTP data or private documents.

## Acceptance criteria

The acceptance criteria are AC-01 ... AC-09 in `docs/requirements.csv`. In short: every main text switches between kk / ru / en and `<html lang>` follows; education, subjects, projects, contact and plans are present and true; at 375 px there is no horizontal scrolling and the menu works; the chosen language is remembered; no phone number, address, grades or documents are published; every image has alt text; no broken links or `http://` assets; the site works over HTTPS.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
