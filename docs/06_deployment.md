# Deployment and launch

## Hosting platforms (all must use HTTPS)

- InfinityFree (free hosting and free subdomain) - the website, over HTTPS with InfinityFree's system-wide certificate for free subdomains. URL: https://karakat-zhaslan.infinityfree.io
- GitHub - the public source repository: https://github.com/ka1akat/tsis01-24B031781
- Claude (claude.ai) - the vibe-coding platform; a private preview of the site was used during development (https://claude.ai, owner-only, not a hosting platform for the release).

No host or domain was bought.

## Public URL

https://karakat-zhaslan.infinityfree.io

## Release tag

`v1.0` marks the graded commit. Its full 40-character SHA (from `git rev-parse v1.0`) is entered in the submission form.

## Launch date

6 December 2026.

## Screenshots

- [evidence/deployed-mobile-ru.jpg](evidence/deployed-mobile-ru.jpg) - the live site at 375 px, Russian.
- [evidence/final-desktop-kk.jpg](evidence/final-desktop-kk.jpg), [final-desktop-ru.jpg](evidence/final-desktop-ru.jpg), [final-desktop-en.jpg](evidence/final-desktop-en.jpg) - the release version, desktop.

## Steps

1. Created a free InfinityFree account and a hosting account with the free subdomain karakat-zhaslan.infinityfree.io.
2. Tried to request an SSL certificate in the InfinityFree panel; the panel answered that free subdomains no longer support custom certificates and are automatically protected by a system-wide certificate, so no extra step was needed for HTTPS.
3. Uploaded `karakat-site.zip` (the contents of `src/`) into `htdocs` with "Upload & Unzip" in the InfinityFree File Manager (filemanager.ai). The control panel itself (cPanel) was unreachable that day, but the File Manager worked.
4. Checked the live site: everything worked, but the security headers were missing because the hidden `.htaccess` was not extracted. Created `.htaccess` in `htdocs` by hand with the same content and checked again.
5. Ran the deployed checks on the HTTPS address (results in `tests/results-deployed.json`, rows `*-web` in docs/tests.csv).
6. Checked the site by hand on desktop and on a phone in all three languages (manual test, docs/04_testing.md).

## Checks on hosted site

Run on 6 December 2026 on https://karakat-zhaslan.infinityfree.io:
- HTTPS works (InfinityFree system-wide certificate), HTTP 200, no `http://` resources (19 files loaded).
- All checker markers present: `lang-kk`, `lang-ru`, `lang-en`, `menu`, and the eight `data-section` blocks.
- Language switching kk / ru / en changes the text, `<html lang>` and the title; the choice is saved in `localStorage`.
- At 375x812 no horizontal scrolling in any language; the menu opens.
- Every image has alt text in all three languages.
- Security headers are sent (Content-Security-Policy, X-Content-Type-Options, Referrer-Policy, X-Frame-Options, Permissions-Policy); directory listing is refused.
- Typing the address with a trailing dot (`karakat-zhaslan.infinityfree.io.`) gives a certificate warning in Safari; the correct address without the dot works.

## Hosting limitations

- InfinityFree free accounts have daily limits on hits and CPU; a very large number of visitors could make the site temporarily unavailable.
- The free subdomain belongs to InfinityFree; if the account is inactive for a long time it can be suspended.
- InfinityFree blocks many automated clients (the build environment could not reach the site), and adds a `?i=1` parameter on the first visit as part of its browser check.
- The InfinityFree control panel was temporarily unreachable on the launch day; files were managed with the separate File Manager.
