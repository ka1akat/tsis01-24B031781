# TSIS #01 personal website - Karakat Zhaslan

A personal website in Kazakh, Russian and English, built through a documented vibe-coding workflow for the KBTU Software Engineering course (Teacher-Supervised Individual Study #01).

## Student

- Name: Zhaslan Karakat
- Student ID: 24B031781
- Group: Tue, 13 - 16
- Programme: Information Systems, KBTU, 3rd year

## Links

- Website: https://karakat-zhaslan.infinityfree.io
- Repository: https://github.com/ka1akat/tsis01-24B031781
- Vibe-coding platform: Claude (claude.ai, model Claude Opus 5.5) - see `ai/` and `docs/05_ai_review.md`

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

## Scope

One static page (HTML, CSS, JavaScript) with eight sections: intro (scrapbook collage and About me), education, subjects, activities (achievements, hobbies, USA photo journal), projects, plans, contact and a one-line privacy statement. Full Kazakh, Russian and English versions switch on the page; the choice is remembered. No login, no forms, no database, no cookies. Hosted on InfinityFree with HTTPS.

## How to run

The site needs no build step.

```bash
# view locally
cd src
python3 -m http.server 8000      # then open http://localhost:8000

# run the automated tests (Python 3 + Playwright + Node.js)
pip install playwright && python3 -m playwright install chromium
cd tests && npm install && cd ..
python3 tests/site_check.py                      # local copy
python3 tests/site_check.py https://karakat-zhaslan.infinityfree.io   # deployed site
python3 tests/make_tests_csv.py                  # rebuild docs/tests.csv
```

Deploy: upload the contents of `src/` (including the hidden `.htaccess`) to `htdocs` on InfinityFree with the File Manager or FTP. Details: `docs/06_deployment.md`.

## Repository map

```
README.md, AGENTS.md, LICENSES.md, submission.json
src/                 website files exactly as uploaded to htdocs
  index.html         structure, checker markers (data-testid, data-section)
  css/style.css      all styles and animations
  js/i18n.js         all texts in kk / ru / en (one dictionary)
  js/main.js         language switch, cut-out name, menu, photo stack, flip cards
  js/early.js        marks that JavaScript runs (loaded in <head>)
  assets/            images (jpg/webp), fonts (woff2 + OFL licenses), favicon
  .htaccess          HTTPS redirect and security headers
docs/                01-08 reports, requirements.csv, tests.csv, diagrams/, evidence/
ai/                  exchange-01.md ... exchange-07.md (AI conversation records)
tests/               site_check.py (automated tests), make_tests_csv.py, results-*.json
submission/          01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```
