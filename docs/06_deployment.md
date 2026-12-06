# Deployment and launch

## Hosting platforms (all must use HTTPS)

- InfinityFree (free hosting and free subdomain) - the website, over HTTPS with InfinityFree's system-wide certificate for free subdomains. URL: https://karakat-zhaslan.infinityfree.io
- GitHub - the public source repository: https://github.com/ka1akat/tsis01-24B031781
- Claude (claude.ai) - the vibe-coding platform; a private preview of the site was used during development (https://claude.ai, owner-only, not a hosting platform for the release).

No host or domain was bought.

## Public URL

https://karakat-zhaslan.infinityfree.io

## Release tag

`v1.0` - full commit SHA: SHA-PENDING (from `git rev-parse v1.0`).

## Launch date

6 December 2026.

## Screenshots

DEPLOY-SCREENSHOTS-PENDING (desktop and mobile screenshots of the public HTTPS site in kk, ru and en, saved in docs/evidence/).

## Steps

1. Created a free InfinityFree account and a hosting account with the free subdomain karakat-zhaslan.infinityfree.io.
2. Tried to request an SSL certificate in the InfinityFree panel; the panel answered that free subdomains no longer support custom certificates and are automatically protected by a system-wide certificate, so no extra step was needed for HTTPS.
3. Uploaded the contents of `src/` (including the hidden `.htaccess`) into `htdocs` with the InfinityFree File Manager.
4. Opened the HTTPS address and ran the automated tests against it: `python3 tests/site_check.py https://karakat-zhaslan.infinityfree.io` (results in `tests/results-deployed.json`, rows `*-web` in docs/tests.csv).
5. Checked the site by hand on desktop and on a phone in all three languages.

## Checks on hosted site

DEPLOYED-CHECKS-PENDING

## Hosting limitations

- InfinityFree free accounts have daily limits on hits and CPU; a very large number of visitors could make the site temporarily unavailable.
- The free subdomain belongs to InfinityFree; if the account is inactive for a long time it can be suspended.
- InfinityFree shows a short browser check page to some first-time visitors and automated tools.
