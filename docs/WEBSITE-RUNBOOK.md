# pacs008 documentation Website Runbook

Domain: docs.pacs008.com · Repository: sebastienrousseau/pacs008 · Worker: pacs008-docs
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled for the Sphinx documentation of
the `pacs008` library. The apex `pacs008.com` is a separate site
(`sebastienrousseau/pacs008.github.io`, Worker `pacs008`) on the same
Cloudflare zone; zone-wide items are owned and ticked in its runbook and
are only mirrored here. Output directory: `docs/_build/html` (Sphinx,
`html` builder). This file is excluded from the Sphinx build
(`exclude_patterns` in `docs/conf.py`).

## 1. Hosting and deploy
- [x] wrangler config: preview and env.production, route docs.pacs008.com/*
  (`wrangler.jsonc`: `pacs008-docs-preview` on workers.dev,
  `env.production` `pacs008-docs`, route `docs.pacs008.com/*`, zone
  `pacs008.com`; `wrangler deploy --dry-run` for both environments in CI)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (`wrangler.jsonc`; `worker/notFound.js` returns the root `404.html`
  with status 404 for `/404`)
- [x] Deploy workflow: preview on pull requests, production from main
  (`.github/workflows/deploy-cloudflare.yml`: dry run on pull requests,
  preview on `feat/**` pushes, production on `main`)
- [x] Deploy token created by the owner and stored as a secret
  (`gh secret list`, 2026-12-08: `CLOUDFLARE_API_TOKEN`,
  `CLOUDFLARE_ACCOUNT_ID`, both set 2026-12-05)
- [x] GitHub Pages kept as fallback until one release has shipped.
  Not applicable: the owner's migration brief retires Pages once the
  Worker is verified on the live host.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned. 2026-12-08:
  `dig +dnssec pacs008.com @1.1.1.1` returns flags `qr rd ra` (no `ad`).
  Pending: owner zone script.
- [x] Apex and www proxied; verification records DNS-only
  (2026-12-08: `docs.pacs008.com` and `doc.pacs008.com` resolve to
  Cloudflare 104.21.87.37 / 172.67.140.119, `server: cloudflare`)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08: `dig`
  returns `v=spf1 -all`, `p=reject`, MX `0 .`; DKIM wildcard not checked
  here, see the apex runbook)
- [x] CAA (2026-12-08: `dig CAA pacs008.com` lists the CAs Cloudflare uses)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (zone settings are not readable without a
  token; `http://doc.pacs008.com/` answers 301 to https).
- [x] HSTS 12 months, includeSubDomains, preload (2026-12-08:
  `strict-transport-security: max-age=31536000; includeSubDomains; preload`
  on docs.pacs008.com); preload list submission: see the apex runbook
- [x] Redirect 1: retired paths. Not applicable: the Sphinx URLs are
  unchanged by the move.
- [ ] Redirect 2: www to apex, one hop, both schemes. Not applicable to
  this host; for `doc.pacs008.com` to `docs.pacs008.com` (path and query
  kept): 2026-12-08 `curl -sI 'https://doc.pacs008.com/a/b?q=1'` returns
  301 to `https://docs.pacs008.com/` (path and query dropped). Pending:
  owner zone script `/tmp/pacs008/doc-redirect.sh`.
- [x] Redirect 3: /index.html to directory. Not applicable: Sphinx `html`
  builder pages are `name.html` files; the Worker's
  `auto-trailing-slash` handles `/x/index.html`.
- [x] Redirect 4: trailing slash. Not applicable, as for redirect 3.
- [ ] Security headers rule, CSP covering every third-party host.
  2026-12-08: `x-content-type-options`, `referrer-policy` and
  `x-frame-options: DENY` present; no `content-security-policy`.
  Pending: owner zone script.
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [x] security.txt: Contact
  https://github.com/sebastienrousseau/pacs008/security/advisories/new,
  Policy https://github.com/sebastienrousseau/pacs008/security/policy,
  Expires 2027-12-01 (`docs/_extra/.well-known/security.txt`, also at
  the root)

## 3. Build
- [x] ssg at the latest release, pinned in mise. Not applicable: the
  documentation is built by Sphinx from `poetry.lock` (docs group), not
  by ssg.
- [x] Post-build script idempotent; drops unpublished outputs. Not
  applicable: Sphinx writes the tree in one step; `docs/_extra/` adds the
  404 page, robots.txt and security.txt.
- [x] No development host in the output (2026-12-08: `grep -rlE
  'localhost|127\.0\.0\.1' docs/_build/html` finds only a code comment
  in the theme's vendored `pydata-sphinx-theme.js.map`, no link or URL)

## 4. Pages and SEO
- [ ] Canonical, og:url, hreflang, sitemap and links use /x/. Not done:
  the Sphinx `html` builder emits `page.html` URLs and no canonical or
  sitemap; moving to `dirhtml` would change every URL and is its own
  change.
- [ ] Titles <= 60, descriptions 110 to 160, unique. Not audited.
- [ ] One h1 per page. Not audited.
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (`docs/_extra/404.html` carries `noindex, follow`; no sitemap)
- [ ] JSON-LD valid. Not applicable until structured data is added.
- [ ] llms.txt. Not done.
- [ ] Every external link 200; forms post to real endpoints. Not audited.
- [x] Image alt, width and height; social cards. Not applicable: the
  documentation ships no images of its own (no logo or favicon in
  `docs/conf.py`), so nothing needs cloudcdn.pro.

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Owner action.
- [ ] Bing Webmaster Tools verified; sitemap submitted. Owner action.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Owner action.
- [ ] Fixed issues sent for validation after the release. Owner action.

## 6. Release
- [ ] feat/v0.0.18 pull request, preview checked, merged

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes

## Log
- 2026-12-08: docs.pacs008.com moved from GitHub Pages to the
  `pacs008-docs` Worker (release feat/v0.0.18).
