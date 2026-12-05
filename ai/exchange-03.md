---
id: 3
date: 2026-12-06
tool: Claude (claude.ai chat with shell, browser and GitHub access)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary

At about 03:45 I agreed to Claude's plan: I would sleep while Claude prepared the tests, the review and the documents. Claude wrote and ran an automated test suite in a real browser and recorded the results.

## Exact prompt

Context - Claude's question before my answer:

> Сейчас почти 4 утра. Дальше два варианта: 1. Идёшь спать. Я за это время готовлю README, тесты, AI-ревью, рефлексию, PDF-отчёты и презентацию. Утром ты делаешь InfinityFree и ручной тест с подругой. 2. Делаем InfinityFree сейчас, это 15-20 минут. Как тебе удобнее?

My prompt:

> Хорошо, пошла спать

## Complete response

> Спокойной ночи! Пока ты спишь, сделаю всё, что не требует тебя. Утром оставлю короткий список того, что нужно от тебя.
>
> (Claude installed html-validate 9.4.1 and axe-core 4.10.3, tried to install Firefox and WebKit - blocked by the network - and wrote `tests/site_check.py` with 19 tests mapped to AC-01 ... AC-09.)
>
> First run output:
> ```
> T-01 PASS ... T-17 PASS
> T-18 FAIL - code quality: 2 errors: src/index.html:66:21: error [no-redundant-role] Redundant role "list" on <ul> | src/index.html:234:35: error [no-redundant-role] Redundant role "list" on <ul>
> T-19 PASS - security: no matches
> 18/19 passed; failed: ['T-18']
> ```
> Первый прогон нашёл настоящий дефект (T-18): лишний атрибут role="list" на списках, валидатор считает это ошибкой. А axe-core дал мелкое предупреждение про роль button на карточках предметов. Его разберу в AI-ревью. Сохраняю результаты первого прогона как доказательство и исправляю.
>
> Second run: `19/19 passed`.

## Output used

- `tests/site_check.py`, `tests/make_tests_csv.py`, `tests/package.json`, `docs/tests.csv`, `docs/04_testing.md`.
- Evidence: `tests/results-local-run1.json` (first run with the failure), `tests/results-local.json`, screenshots `docs/evidence/t01-kk-local.png`, `docs/evidence/t07-mobile-menu-local.png`.

## Problems found

- The redundant `role="list"` (D-09) and the `aria-allowed-role` warning (D-10).
- Cross-browser testing could not be automated for Firefox/Safari in this environment.
- The first draft of the testing document gave the page weight as 1.3 MB without measuring; Claude measured it (600 KB first screen, 1.35 MB whole page) and corrected the text.

## Changes made

- Removed the redundant roles (commit 7b69dcd); the `aria-allowed-role` issue was fixed in the review (commit 877b90f).
- Added manual tests on Safari and a phone with another person to the plan.

## Verification sources

- html-validate rule documentation (`no-redundant-role`), axe-core rule `aria-allowed-role`, the WCAG-based axe-core 4.10.3 rule set.
