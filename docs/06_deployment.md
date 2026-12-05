# Deployment and launch

## Hosting platforms (all must use HTTPS)

- InfinityFree (free hosting and free subdomain) - the website, over HTTPS with the free SSL certificate. URL: SITE-URL-PENDING
- GitHub - the public source repository: https://github.com/ka1akat/tsis01-24B031781
- Claude (claude.ai) - the vibe-coding platform; a private preview of the site was used during development (https://claude.ai, owner-only, not a hosting platform for the release).

No host or domain was bought.

## Public URL

SITE-URL-PENDING

## Release tag

`v1.0` - full commit SHA: SHA-PENDING (from `git rev-parse v1.0`).

## Launch date

6 December 2026.

## Screenshots

DEPLOY-SCREENSHOTS-PENDING (desktop and mobile screenshots of the public HTTPS site in kk, ru and en, saved in docs/evidence/).

## Steps

1. Created a free InfinityFree account and a hosting account with a free subdomain.
2. Activated the free SSL certificate for the subdomain and waited until the HTTPS address opened.
3. Uploaded the contents of `src/` (including the hidden `.htaccess`) into `htdocs` with the InfinityFree File Manager.
4. Opened the HTTPS address and ran the automated tests against it: `python3 tests/site_check.py https://SITE-URL` (results in `tests/results-deployed.json`, rows `*-web` in docs/tests.csv).
5. Checked the site by hand on desktop and on a phone in all three languages.

## Checks on hosted site

DEPLOYED-CHECKS-PENDING

## Hosting limitations

- InfinityFree free accounts have daily limits on hits and CPU; a very large number of visitors could make the site temporarily unavailable.
- The free subdomain belongs to InfinityFree; if the account is inactive for a long time it can be suspended.
- InfinityFree shows a short browser check page to some first-time visitors and automated tools.
