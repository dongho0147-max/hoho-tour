# PHOTO-NEEDS and handoff: High1 guide (2026-12-04)

Slug: jeongseon-high1-ski-snow-world-cable-car-2026-27 (EN + .kr). Region "gangwon" assumed.

## data/premium_stays.yaml (REVISED 5 Dec: stay now fits the ski base)
Boss instruction 5 Dec: each ski guide links a stay that fits that resort. The Palace Hotel is about 15 minutes by car from the lifts, so it is replaced by the resort's own condo, which Klook puts 100 m (about 2 minutes on foot) from High1 Ski. Remove the old id jeongseon-high1-palace-hotel from premium_stays if you added it.
```yaml
jeongseon-high1-condominium:
  name: "High1 Condominium"
  name_ko: "하이원 콘도미니엄"
  provider: "Klook"
  href: "https://www.klook.com/en-US/hotels/detail/68037-high1-condominium/?aid=145455"
  image: "images/photos/stay-high1-condominium-klook.webp"
  credit: "Photo: Klook hotel listing"
```
Klook en-US page, 5 Dec: from US$67.48 per night (USD, not converted), 4.5/5 from 610 reviews, 100 m to High1 Ski, room plus 7-hour lift packages for 2. Fallback: High1 Palace Hotel and CC (Klook 341036, 87,577 KRW from, 4.4/5, about 15 min by car). High1 Grand Hotel Main Tower (Klook 119813, 477 rooms, 4.4/5, 935 reviews) is about 5 minutes by car and showed no rate.

## Before going live
1. Open the Klook destination link (seen as en-AU) and the hotel link. Keep ?aid=145455. A destination page is weaker than an activity link, so swap in a High1 ski activity if the agent finds one.
2. Pins geocoded (ski house 265-1 High1-gil; condo pin is the resort address 265-1 High1-gil, not the condo itself).
3. Season label: High1 price page has no label.

## Photo needs
1. jeongseon-high1-01 (hero): bright slope.
2. jeongseon-snow-world-01: Snow World (opens 4th week Dec, so maybe stock or official).
3. jeongseon-cable-car-01: Undantago or Crystal cable car.
4. stay-high1-palace-klook: Klook listing image only.

## Unverified, left out
- Opening date (24 Nov per blogs vs 27 Nov per VisitKorea), notice 163273 is an image.
- Shuttle timetables, Seoul fares, paid ski bus.
- Which slopes are open on the day, Snow World actual opening.
- Condo pin: geocoded to the resort address, so check it.

## Sources
- https://m.high1.com/ski/contents.do?key=750
- https://www.high1.com/www/selectBbsNttView.do?bbsNo=85&key=611&nttNo=163273&pageIndex=1&searchCnd=all
- https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=1596063
- https://zerojun.co.kr/high1-ski-guide/ , https://bro.tjinmoney.com/high1-ski-baro/
- https://www.klook.com/ko/hotels/detail/341036-high1-palace-hotel--cc/
