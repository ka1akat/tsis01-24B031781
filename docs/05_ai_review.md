# AI workflow and agentic review

## How AI was used

All code and documents were produced with Claude (Anthropic, model Claude Opus 5.5) in one long chat on 6 December 2026, with a shell, a real Chrome browser (Playwright) and access to this GitHub repository. The six key exchanges are saved in `ai/exchange-01.md` ... `ai/exchange-06.md` and cover planning, implementation, testing, debugging, refactoring and review.

Context engineering - instead of short vague prompts, the AI was given:
- the full assignment and submission guide (the two PDFs) and the repository template (zip);
- my real content: school, subjects, achievements, plans, photos, certificates, internships;
- visual references (screenshots of five design examples);
- constraints: three languages, the checker markers (`data-testid`, `data-section`), no grades or phone number, free InfinityFree hosting, the colour palette (light blue and brown);
- feedback after every preview ("the name covers my photo", "why is DevOps everywhere", "my major is Information Systems", "nothing is visible on the camera").

## Context given to the agent for the review

For the review (exchange 06) the agent was asked to read `src/index.html`, `src/css/style.css`, `src/js/main.js`, `src/js/i18n.js` and `docs/requirements.csv`, and to check the code against four areas from the assignment: the requirements (FR/NFR/AC), security, accessibility and maintainability. It also used the output of the automated tools (axe-core 4.10.3, html-validate 9.4.1, the Playwright test suite in `tests/site_check.py`).

Honest note: the review was done by the same Claude session that wrote the code (no separate reviewer tool was available for free). To reduce "grading its own work", every finding was checked with a tool or a test before a decision was made, and I made the final decisions.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Remove CSS rules that are no longer used after the redesigns (`.contact__mail`, `.contact__mail a`). | accepted | Dead code makes the stylesheet harder to maintain (NFR-07); a script that compared CSS classes with HTML/JS found them unused. | commit 877b90f, `src/css/style.css` |
| R-02 | Give the KK / RU / EN buttons full accessible names in their own language (`aria-label="Қазақша"`, `"Русский"`, `"English"`) and a `lang` attribute. | accepted | A screen reader reads "K K" for the short label; the full name in the right language is clearer (NFR-03). | commit 877b90f, `src/index.html`; T-12, T-14 |
| R-03 | Add security headers for the Apache hosting: HTTPS redirect, Content-Security-Policy, `nosniff`, `Referrer-Policy`, `X-Frame-Options`, no directory listing. Move the inline `<script>` in `<head>` to a file so the CSP can forbid inline scripts. | accepted | Improves NFR-05 (security) at no cost. Verified by serving the site locally with the same CSP header: no CSP errors, all features work. Each block is wrapped in `<IfModule>` so a missing module cannot break the site. | commit 877b90f, `src/.htaccess`, `src/js/early.js` |
| R-04 | Preload the fonts used on the first screen (Rubik, Caveat) instead of Cormorant, and mark the hero image `fetchpriority="high"`. | accepted | After the collage redesign the old preload pointed to a font that the first screen no longer needs first (NFR-06 performance). | commit 877b90f, `src/index.html` |
| R-05 | Subject flip cards: `role="button"` on `<article>` is not allowed by ARIA (axe-core rule `aria-allowed-role`, 6 nodes). The agent suggested wrapping the whole card in a `<button>`. | corrected | Wrapping is invalid HTML: a `<button>` cannot contain the `<h3>` heading. Instead the card keeps its heading, and the hint text "Hover or tap to flip" became a real `<button aria-expanded>`; clicking anywhere on the card still flips it. axe-core then reported 0 violations. | commit 877b90f, `src/index.html`, `src/js/main.js`; T-04, T-12 |
| R-06 | Add a cookie consent banner. | rejected | The site sets no cookies and has no analytics. It stores only the chosen language in `localStorage`, which is a functional setting kept in the visitor's own browser and is explained in the privacy line. A banner would add noise without protecting anyone. | `src/js/main.js` (only `site-lang` is stored); T-16 |
| R-07 | Translate the names "LinkedIn", "GitHub", "Work and Travel USA", "IGM Elevate Internship Program'26" and "a1qa" into Kazakh and Russian. | rejected | They are proper names of products, programmes and companies; translating them would be misleading. The surrounding sentences are translated. | `src/js/i18n.js` |

Totals: 4 accepted, 1 corrected, 2 rejected.

## Other AI suggestions that were checked and changed

- The first AI draft of the site text called me a "Computer Science" student; I corrected it to Information Systems (commit 5642e0e).
- The AI repeated DevOps in many places; after my feedback the profile was made broader (data, web, QA, DevOps) (commits 918376b, 2850041, 852a8dc).
- The AI proposed a camera-screen photo viewer; it cropped portrait photos too much, so I asked to revert it (commit 313ecbf).
