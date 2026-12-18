# Tone guide (pilot): plain first-timer review voice

Extracted 2026-12-13 from the Seoul 3-day guide pilot (PR #9). The voice is
polite and plain: KR stays in 존댓말, EN stays in plain first-person-plural
free prose. One idea per sentence, no textbook framing, no superlative the
writer cannot stand behind.

## Rules

1. Say what the reader does, not what the guide promises. ("That is the
   promise of this guide" -> cut.)
2. Prefer concrete verbs over adjectives: "Go early" beats "Start early";
   "quietest" beats "best" when the reason is crowds.
3. No superlative without evidence: "calmest place in central Seoul" ->
   "quietest walk" tied to the reader's own tired feet.
4. Keep every fact identical in a swap. Never invent a price, a wait time,
   or an opening hour. If a sentence needs a fact nobody verified, leave
   the sentence alone and mark it "field check needed".
5. Shorten, do not decorate. If a swap does not make the sentence shorter
   or clearer, do not make it.

## Pilot swaps (Seoul 3-day guide, EN 5 + KR 4)

### EN

| Before | After | Why |
|--------|-------|-----|
| Three days is the sweet spot for a first trip to Seoul. One day is a blur. Five days lets you add Busan or Jeju. Three days covers the palace and the old streets, with time left over for the food alleys and the river, and you still get an evening to yourself. That is the promise of this guide, and the plan below is built to keep it. | Three days is enough for a first trip to Seoul. One day feels rushed, and five days is when you would add Busan or Jeju. In three days you can see the palace and the old streets, eat through the food alleys, walk the river, and still keep one evening free. That is what this plan is built around. | "Sweet spot" and "promise of this guide" are guidebook framing; the rewrite says the same plan in the reader's terms. |
| Start early. The palaces are best before the tour buses arrive. | Go early. The palaces are quietest before the tour buses arrive. | "Best" is vague; the reason is quiet, so say quiet. |
| It is the calmest place in central Seoul after a long day. | After a long day on your feet, it is the quietest walk in central Seoul. | Unverifiable superlative ("calmest place") -> a claim tied to the reader's experience. |
| Myeongdong is a shopping district first and a food street second, but the street food is the point for most first-timers. Grilled lobster tails, egg bread, tteokbokki, and Korean fried chicken cups. Share, so you can try more. | Myeongdong is for shopping first, but most first-timers come for the street food: grilled lobster tails, egg bread, tteokbokki, and fried chicken cups. Order one of each and share, so you can try more. | Shorter, same facts; the sharing advice becomes an action. |
| If you want one last real experience, eat at a place with no English menu. | For one last real meal, pick a place with no English menu. | "Real experience" is vague; "real meal" says what to do. |

### KR

| Before | After | Why |
|--------|-------|-----|
| **일찍 나서세요.** 단체 관광버스가 오기 전이 궁궐을 둘러보기 가장 좋은 시간이에요. | **일찍 가세요.** 단체 관광버스가 오기 전이 가장 한산해요. | "가장 좋은 시간"은 막연하고, 이유는 한산함이라 한산하다고 말한다. |
| 북촌 남쪽이 **인사동**이에요. 전통 공예품 가게와 찻집이 모인 거리예요. | 북촌 남쪽이 **인사동**이에요. 공예품 가게와 찻집이 줄지어 선 거리예요. | 교과서식 설명을 눈앞 풍경으로 바꾼다. |
| **저녁에 20분쯤** 산책하기 좋고, 밤에는 조명이 켜져요. 입장료도 없어요. | **저녁에 20분쯤** 걷기 좋고, 밤이면 조명이 켜져요. 돈도 안 들어요. | "산책하기 좋고"를 걷는 동작으로, "입장료도 없어요"를 쉬운 말로 푼다. |
| **광장시장**은 서울의 오래된 시장 중 하나로, **먹거리로 유명해요.** 빈대떡, 마약김밥, 칼국수를 맛보세요. 배는 비우고 현금은 챙겨 가서 맛있어 보이는 걸 고르면 돼요. | **광장시장**은 서울에서 오래된 시장 중 하나예요. 먹거리로 유명하고요. 빈대떡, 마약김밥, 칼국수부터 맛보세요. 배는 비우고, 현금은 챙기고, 맛있어 보이는 걸로 고르면 돼요. | 문장을 짧게 쪼개고 행동 순서대로 나열한다. |

## Photo runs (same pilot)

Two back-to-back collage pairs in each language (Bukchon/Insadong 4+5
photos, Cheonggyecheon 2+3) now have one transition line between them, and
`layouts/shortcodes/collage.html` emits a `<figcaption>` from each photo's
alt text, so every photo carries its own caption at 390px (2-column grid,
unchanged). No photo was added, removed, or reordered.
