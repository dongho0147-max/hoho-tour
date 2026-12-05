# Module structure Phase 1: places pages, summary cards, caution box

Design requested by main 2026-12-04, approved same day (boss 16:26/16:32). Pilot: ski resorts. Status 2026-12-05: scaffold built, everything draft, nothing live.

## Goal

Each thing (sight, tour, food, stay) gets its own detail page holding the latest facts. Route guides no longer repeat those facts; they assemble module summary cards that point at the detail pages. Every guide gets one fixed caution box for the route's must-know warnings. Reason: route changes, photo-card production and seasonal swaps get cheaper because each fact has one home.

## Pieces (all present in the repo as of this commit)

1. `content/places/<slug>.md` / `.kr.md`: item pages. Front matter `type: attraction-item`, plus `summary:` and optional `card_note:` which feed the cards. Public URL will be `/places/<slug>/`.
2. `layouts/shortcodes/place-card.html`: `{{< place-card "ski-high1" >}}` renders the item page's title and summary as a card and links the full page. A missing slug is a build warning, never a broken link.
3. `layouts/shortcodes/keybox.html`: `{{< keybox >}}...{{< /keybox >}}`, the fixed caution box. Default title "Know before you go" / "가기 전에 꼭".
4. `layouts/places/single.html` and `list.html`: minimal templates reusing the site base.

## Migration plan (existing URLs never change)

- Stage 0 (this commit): all pilot files in the repo with `draft: true`. Normal builds and the live site do not publish them; only `--buildDrafts` shows them. Verified: normal build clean and places-free, draft build renders the item page and a working card.
- Stage 1, ski pilot: finish the six resort item pages (ski-high1 is staged; ski-mona-yongpyong, ski-alpensia, ski-vivaldi-park, ski-muju-deogyusan, ski-elysian-gangchon follow from the v2 bundle set), rewrite the bundle's `[Full page](/blog/ski-*)` links to `/places/ski-*`, keep the jeongseon-high1 guide on its own slug with one card and one keybox. Crawl-check the draft build, then flip `draft` flags page pair by page pair, not all at once.
- Stage 2: extend to tours, food and stays only after the ski pilot is reviewed live.

## Rules carried over

- One fact home: prices, hours and closure notes live on the item page; guides carry cards, not copies.
- No filler pages: an item with too little substance is not created (boss, 16:32).
- Regions and themes must already exist in `data/`; Klook links en-US with `aid=145455`; photo credits per PHOTO-CREDITS.md.

## Open items

- Five resort item pages still to stage from the v2 set.
- Ski photos: PHOTO-NEEDS v2 already with the photo team.
- Naejangsan hotel pick on Klook: on hold per main.
