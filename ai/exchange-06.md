---
id: 6
date: 2026-12-06
tool: Claude (claude.ai chat with shell, browser and GitHub access)
model: Claude Opus 5.5
stage: review
---
## Prompt summary

As part of the overnight plan I agreed to (see exchange 03), Claude reviewed the code as an agent against the requirements, security, accessibility and maintainability, using the output of axe-core, html-validate and the test suite. Every finding was checked before a decision. The decisions are listed in docs/05_ai_review.md.

## Exact prompt

The plan I agreed to (Claude's message) included: "Я за это время готовлю README, тесты, AI-ревью, рефлексию, PDF-отчёты и презентацию." My answer: "Хорошо, пошла спать".

The review task as Claude set it for itself (context given):

> Review src/index.html, src/css/style.css, src/js/main.js and src/js/i18n.js against docs/requirements.csv (FR, NFR, AC), security, accessibility and maintainability. Use the results of tests/site_check.py, axe-core 4.10.3 and html-validate 9.4.1. For every finding: verify it with a tool or a test, then accept, correct or reject it with a reason.

## Complete response

> Ревью-находки:
> - R-01 Unused CSS after the redesigns (`.contact__mail`): a script compared CSS classes with HTML/JS and found it unused. Accept.
> - R-02 Language buttons are read as "K K" by screen readers. Add aria-label in their own language and a lang attribute. Accept.
> - R-03 No security headers on the hosting. Add .htaccess: HTTPS redirect, Content-Security-Policy, nosniff, Referrer-Policy, X-Frame-Options, no directory listing; move the inline script in <head> to js/early.js so CSP can forbid inline scripts. Accept - verified by serving the site locally with the same CSP: "letters: 7 html.js: True font: True ... csp messages: none".
> - R-04 The preload points to Cormorant, but the first screen now uses Rubik and Caveat; the hero image should have fetchpriority="high". Accept.
> - R-05 axe-core aria-allowed-role on the six subject cards (role="button" on <article>). Suggested fix: wrap each card in a <button>. Corrected: a <button> cannot contain an <h3>, so the hint "Hover or tap to flip" becomes a real <button aria-expanded>, and a click anywhere on the card still flips it. After the fix axe-core: "violations: none".
> - R-06 Add a cookie consent banner. Reject: the site sets no cookies and has no analytics; only the language code is kept in localStorage.
> - R-07 Translate LinkedIn, GitHub, Work and Travel USA, IGM Elevate Internship Program'26 and a1qa. Reject: proper names.
>
> Ревью-правки работают: axe-core теперь не находит ни одного нарушения доступности. Test suite: 19/19 passed. Commit 877b90f.

## Output used

- Commit 877b90f: `src/.htaccess`, `src/js/early.js`, changes in `src/index.html`, `src/js/main.js`, `src/css/style.css`.

## Problems found

- The review was done by the same AI session that wrote the code, so it could be biased; this is why every finding was checked with a tool, and why the review table also lists AI suggestions I rejected or corrected myself.
- While writing docs/05_ai_review.md Claude first referenced a commit id that did not exist; it listed `git log` and replaced it with the real ids.

## Changes made

- All accepted and corrected items applied; docs/05_ai_review.md written with evidence.

## Verification sources

- axe-core rule `aria-allowed-role`; HTML standard: content model of `<button>` (phrasing content, no headings); MDN pages on Content-Security-Policy and `fetchpriority`; local CSP test.
