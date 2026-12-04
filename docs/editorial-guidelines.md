# HOHO Tour Editorial Guidelines (2026-12-01)

How guides are written, who each language is for, and when a hub goes public.
Source of truth for the Top 4 / Top 5 convergence (2026-12-01).

## EN vs KR: two audiences, not two translations

- **EN** is for a first-time visitor to Korea. Lead with what they cannot
  guess: how to get there (subway line, exit, bus number), how to pay
  (card vs cash, T-money), connectivity (eSIM, Wi-Fi), how to book
  (do I need a reservation?), and Korean place names they can paste into
  Naver Map. Assume zero local knowledge; never assume they read Korean.
- **KR** is for a Korean reader planning a real trip. Lead with parking,
  weekend crowding, photo spots, family / with-kids notes, and day-trip
  routing (what order, how long each stop takes). Assume they know the
  country; give them the decisions, not the encyclopedia.
- A KR page is not a translation of the EN page. Same places, different
  decisions. If a section only makes sense in one language, write it only
  there.

## Decision-form writing

Every guide answers, in order: is it worth going? How do I get there?
How do I order / enter / book? Where should I stay nearby? What does it
actually cost? When should I NOT go? Cut anything that does not help one
of those decisions.

- Write only about places we have actually been, or say so plainly
  ("we have not been here yet - this is what the official page says").
- No scores, ratings, or rankings without a stated basis. No invented
  prices, hours, or "best" claims. Unverified numbers stay as
  [확인 필요] until checked live.
- Affiliate links go through the `aff` shortcode (or `affiliate-card`,
  at most one or two per guide, next to the price / where-to-book
  moment). Never paste a raw `klook.com` / `agoda.com` URL with tracking
  parameters typed by hand; the shortcode attaches them.

## Shortcodes (keep it small)

- `aff` - inline affiliate CTA. `affiliate-card` - one booking card.
  Both share `layouts/partials/aff-link.html` for tracking.
- `tip` - one local-tip callout. Short, decision-useful, local.
- Do NOT build rating / photo / spot shortcode systems yet. Revisit
  only when traffic justifies the authoring cost.

## Hub publication criteria

A region hub (`/korea/<slug>/`) goes public only when all of these hold:

1. At least 2 published guides tagged with the region.
2. At least one guide covers transport AND where to stay.
3. A representative photo is ready (1600px+, clear day, no
   recognisable faces, no watermark).
4. No `[확인 필요]` left on prices, hours, or transport facts in those
   guides.
5. The hub blurb in `data/regions.yaml` is written (not "being written").

Until then the hub stays `draft: true` (excluded from the sitemap and
from `/regions/`). The map still shows a "soon" pin. Pohang and Yeosu
are draft as of 2026-12-01.

## Cluster model (Top 5)

Seoul, Busan, and Jeju are the three clusters to finish first: hub +
itinerary + stay + transport + food guides, cross-linked, then the same
shape is copied to the next city. `data/destinations.yaml` centralisation
is deferred (too much work for now).

## New-city freeze (4 weeks)

Until 2026-12-29: no new city hubs or guides for new cities. Finish the
existing 28 guides' UX, monetisation, SEO, and verification first.

## URLs

Keep published URLs stable. If a URL must change, add a 301 redirect
and keep the old one working; never silently break an indexed link.

## lastmod rule (sitemap)

`enableGitInfo: true` feeds `.Lastmod` from git. A commit that only
changes a photo does NOT move a page's lastmod, because the Markdown
file is untouched. When a guide's substance changes, update its front
matter `lastmod:` as well. Never bulk-set lastmod to the build date.

## Photos and collages

- **Collages: never more than 2 photos across, on any screen** (Dongho,
  2026-12-04: "어떠한 경우에도 콜라주는 가로에 2장을 넘기지 말 것"). 3+ photo
  collages re-flow to 2 columns; an odd last photo spans the full width.
  Enforced in CSS (appended by ops: loopcss.sh), so it holds for every
  existing and future collage. Applies to all new guides and photo swaps.

## Premium stay in every route guide

- **Every route guide includes one good premium (high-end) stay pick**
  (Dongho, 2026-12-04). Conditions: only stays with a verified working
  affiliate link (Agoda / Trip.com spec via the affiliate platform agent);
  a pretty stay photo with source/credit. Being rolled out across live
  guides; required item in the new-guide checklist.
- Outbound-link rule expansion (Dongho, 2026-12-04, via main): besides
  klook.com (aid=145455) and licence credit links, verified Agoda /
  Trip.com affiliate links are allowed for the premium stay pick only.
