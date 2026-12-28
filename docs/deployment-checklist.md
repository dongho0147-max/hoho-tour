# Deployment Checklist - HOHO Tour (2026-12-01)

Deployments go through the Cloudflare Deploy Hook, called by the reviewer
(똘마니). There is no GitHub Actions workflow (`deploy.yml` is intentionally
absent) and no one calls `wrangler` or the Cloudflare API from this repo.

## Before any build for review or release (on the PR branch)

Sweep all English guide source files for Korean editorial placeholders before
running Hugo. Do not skip this step for a narrow change or preview. From the
repository root:

```sh
rg -n --glob '*.md' --glob '!*.kr.md' '확인[[:space:]]*필요' content/blog
```

No matches is a pass (`rg` exits 1 on no matches; a tool error is not a pass).
If an editorial placeholder is present, stop before the build. Verify the
fact or replace the placeholder with plain English that says what the reader
should check. Keep legitimate Korean names and quotations intact. Do not turn
an unknown price, hour or travel time into a fact. After the build, repeat the
check on the rendered English guides, including tables and FAQs, and record
how many guides were scanned and how many matches remain (target: zero).

## Before merge (local, on the PR branch)

1. `python3 scripts/validate-site.py` passes (build, H1, affiliate
   tracking, disclosure placement, empty hubs, sitemap, internal links,
   ads flag). The script builds into a temp dir; it never touches
   `public/`.
2. `git status` is clean apart from the PR's own files. `public/` is
   build output and must not be committed.
3. `data/photo-dims.yaml` has no duplicate keys (the script checks).
   A duplicate key fails the Hugo build outright.
4. No new city content during the freeze (until 2026-12-29), no new
   manual `ins.adsbygoogle` units while `params.ads.enabled` is false,
   no `cid` value that was not issued by the Agoda dashboard.
5. Screenshots: desktop 1440px + 390px, EN and KR home, attached to
   the PR. Check the 390px hero (H1 + CTA visible), the map labels,
   and that the Deals tab sits at the bottom-right corner.

## Deploy (reviewer)

1. Merge the PR on GitHub (merge commit, never rebase onto main from
   here - the branch author rebases before review).
2. Call the Cloudflare Deploy Hook once.
3. Wait for the deploy to finish, then run the post-deploy checks.

## After deploy (live, hoho-tour.com)

1. Home EN `/` and KR `/kr/` return 200, open straight on the destinations
   map (no hero band, no quick-nav row), and the H1 is `sr-only`.
2. Spot-check 2-3 guide URLs (EN + KR) return 200, images load.
3. `https://hoho-tour.com/sitemap.xml` (and `/en/` + `/kr/` sitemaps)
   list the newest guides with a current `lastmod`.
4. `https://hoho-tour.com/ads.txt` returns 200 `text/plain`.
5. Klook links on a live guide carry `aid=145455` once, Agoda links
   carry no `cid` until one is issued.
6. If anything fails, say so in the PR / chat with the URL and the
   status code. Do not re-trigger the hook blindly.

## AdSense flag

`params.ads.enabled` is `false` until the AdSense site review for
hoho-tour.com passes. When it passes: set `enabled: true`, set
`params.adsense` client + `slot_home` / `slot_article`, rebuild, and
verify one manual unit renders (and Auto ads does not double-serve
the same placement).

## lastmod rule

`enableGitInfo: true` feeds `.Lastmod` from git. A photo-only commit
does not move a page's lastmod. When a guide's substance changes,
update its front matter `lastmod:` too. Never bulk-set lastmod to the
build date.
