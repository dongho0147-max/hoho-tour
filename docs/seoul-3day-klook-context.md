# Seoul 3-day guide: Klook link context table

Checked 2026-12-13 against `content/blog/seoul-essential-3-day-guide.md`
(EN) and `data/tours.yaml` on main. The live page carried 14 Klook links;
after this PR it carries 11. Agoda stays at 0: `hugo.yaml` has an empty
`agodaCid` (program not joined), so no tracked Agoda link can be added, and
the guide's stay section only cites an Agoda rate in text (Roomrate), not a
link. The discussion allowed 0 Agoda links.

## Count reconciliation (14 before, 11 after)

| # | Where | Activity | In itinerary? | Context | Status |
|---|-------|----------|---------------|---------|--------|
| 1 | Inline `aff`, airport section (L141) | AREX express (1163) | Yes, arrival | "Book the AREX express ticket on Klook" next to the airport arrival text | Kept |
| 2 | Inline `aff`, Day 1 palace (L155) | Hanbok rental (7955) | Yes, Gyeongbokgung | "Book a hanbok rental near Gyeongbokgung" next to the palace text | Kept |
| 3 | Inline `aff`, Day 3 tower (L217) | N Seoul Tower (412) | Yes, tower visit | "Book N Seoul Tower observatory tickets" next to the tower text | Kept |
| 4 | Booking closer, front matter `booking:` | AREX (1163) | Yes, arrival | "Book the AREX express ticket before you land - it sells out on busy weekends" | Kept |
| 5 | Booking closer, front matter `booking:` | Hanbok (7955) | Yes, Day 1 | "Hanbok rental near Gyeongbokgung - entry to the palace is free in hanbok" | Kept |
| 6 | Booking closer, front matter `booking:` | N Seoul Tower (412) | Yes, Day 3 | "N Seoul Tower observatory tickets - skip the ticket line at sunset" | Kept |
| 7 | Tourbox (`data/tours.yaml`, Seoul entry) | AREX (1163) | Yes | Same airport context as #1 | Kept |
| 8 | Tourbox | N Seoul Tower (412) | Yes | Same tower context as #3 | Kept |
| 9 | Tourbox | Hanbok (7955) | Yes | Same palace context as #2 | Kept |
| 10 | Tourbox | DMZ Tour (216) | **No, DMZ is not in this itinerary** | None - the guide never goes to the DMZ | **Removed in this PR** |
| 11 | Tourbox | Nami Island (2528) | **No, Nami is not in this itinerary** | None - the guide never goes to Nami | **Removed in this PR** |
| 12 | Premium stay card (L277) | SIGNIEL SEOUL | Yes, stay | "A high-end hotel as a comfortable base in Seoul" | Kept |
| 13 | Generic `aff` (L275) | Seoul destination page (c13) | Generic | "Explore Seoul tours and tickets on Klook" - no activity, no itinerary context | **Removed in this PR** |
| 14 | Partner widget (site-wide) | Klook | Site-wide | Widget label "Contains affiliate links", no article context by design | Kept |

## Notes

- Rows 4-6 repeat rows 1-3: the same three activities appear once inline
  and once in the booking closer. The closer is the shared
  `booking-checklist.html` pattern used across guides, so the duplication is
  kept here and flagged for a separate, site-wide decision.
- The booking closer hrefs in front matter carry no `?aid=` parameter; the
  template is responsible for appending the affiliate id. Inline `aff`
  links carry `?aid=145455` directly.
- Removing rows 10-11 only touches the Seoul 3-day entry in
  `data/tours.yaml`. The DMZ and Nami activities are still listed under
  their own guides' entries.
