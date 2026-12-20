# DNS Plan — Connect a Domain to GitHub (DID digital ID)

by ERIK IVAN RIVERA AKA "S𖤐S" DBA "D3M13N 𖤐 CAPSULECRAFT"
Status: PREPARED, NOT APPLIED. Erik chose .org. DNS change runs in IONOS only after the in-flight .info reset/reconnect finishes (same session, no parallel domain changes). Nothing here touches
`.com` (live IONOS homepage + mail) or `.info` (MyWebsite Now reconnect in progress).

GitHub Pages apex addresses verified 2026-12-20 against GitHub documentation
(Managing a custom domain for your GitHub Pages site):
A: 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153
AAAA: 2606:50c0:8000::153 / 2606:50c0:8001::153 / 2606:50c0:8002::153 / 2606:50c0:8003::153

## Chosen — houstonsataniccouncil.org (canonical, Erik approved)
DID: `did:web:houstonsataniccouncil.org` → `https://houstonsataniccouncil.org/.well-known/did.json`
Displaces: the stale MyWebsite NOW domain-side target on .org (editor registers no
custom domain; the published MyWebsite site keeps its system address and .info).
Steps:
1. Screenshot/export ALL current .org DNS records in IONOS first (rollback).
   Identify any MX/SPF/DKIM/DMARC — verify in IONOS, values are NOT invented here;
   mail records stay exactly as-is.
2. In GitHub org HoustonSatanicCouncil: create repo `HoustonSatanicCouncil.github.io`
   (browser, empty, public), push this pack, enable Pages (main/root), verify
   https://houstonsataniccouncil.github.io/ serves.
3. Org Settings → Pages → verified domains: add houstonsataniccouncil.org, copy the
   `_github-pages-challenge-HoustonSatanicCouncil` TXT value GitHub issues (never invented),
   add it in IONOS, verify.
4. Repo Settings → Pages → Custom domain: houstonsataniccouncil.org (writes CNAME file).
5. IONOS DNS for .org: replace apex A/AAAA with the four A + four AAAA above;
   `www` CNAME → `houstonsataniccouncil.github.io`. Remove conflicting apex records.
   Keep mail records untouched.
6. Wait for GitHub DNS check + certificate, then tick Enforce HTTPS.
7. Verify apex + www + `/.well-known/did.json` path (template until key ceremony).

## Alternative note only — houstonsataniccouncil.store (not chosen)
DID: `did:web:houstonsataniccouncil.store`. Currently not in use, so nothing is displaced.
Same steps 1–7 with .store substituted. Trade-off: .org reads as the organization;
.store reads as commerce. Either works technically for did:web.

## Rollback (either candidate)
Restore the exported DNS records exactly, remove the custom domain in repo Pages
settings (deletes CNAME), and the domain returns to its prior destination after
propagation (TTL 3600). Mail records were never changed, so mail is unaffected.
Note: once a DID is active on a domain, rolling DNS away breaks resolution —
after activation, domain moves are identity moves and need a rotation plan first.
