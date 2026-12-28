# EEA/UK CMP 도입안 (제안)

작성: 2026-12-09 · 상태: 제안 (승인 전, 발행·비용·키 작업 없음)

## 1. 배경

- 2026-12-06 AdSense 심사 비승인. 12-08 결정으로 재제출은 "콘텐츠 보강 + CMP 도입 후"로 미뤄진 상태.
- Google EU 사용자 동의 정책: EEA, 영국, 스위스 사용자에게 Google 광고 제품(AdSense 포함)을 쓰려면 Google이 인증한 CMP(동의 관리 플랫폼)로 IAB TCF와 연동된 동의 메시지를 띄워야 함.
- 2026-03-01부터 TCF v2.3 전환이 모든 퍼블리셔와 CMP에 필수. 미충족 시 해당 광고 요청이 제한될 수 있다고 Google이 안내.

## 2. 현재 사이트 상태

- AdSense 코드와 ads.txt는 이미 반영됨 (승인 대기 중).
- 분석 도구는 Cloudflare Web Analytics로 쿠키·localStorage를 쓰지 않는 쿠키리스 방식이라 별도 동의 대상이 아님 (공식 문구 확인됨).
- CMP는 아직 없음. 법적 페이지(privacy, cookies, affiliate-disclosure)는 있으나 동의 관리 진입점은 없음.

## 3. 옵션 비교

| 옵션 | 비용 | TCF 인증 | 비고 |
|---|---|---|---|
| A. Google CMP (AdSense 계정의 Privacy & messaging) | 무료 | Google 자체 인증 | 구 Funding Choices가 이곳에 통합됨. 계정에서 유럽 규정 메시지를 만들어 게시하는 방식 |
| B. 인증 서드파티 CMP (Cookiebot, Usercentrics, consentmanager 등) | 무료 티어 있음 | 인증 목록 등재 제품만 가능 | 무료 티어는 페이지 수·트래픽 제한이 있음. 현재 사이트는 사이트맵 기준 234 URL이라 무료 티어 범위를 넘을 수 있음 [확인 필요] |

## 4. 권장

옵션 A (Google CMP) 우선. 무료이고 TCF v2.3 요건을 바로 충족하며, AdSense와 같은 계정에서 관리된다. 계정에서 메시지 게시가 막혀 있으면 옵션 B의 인증 제품 무료 티어가 현재 규모에 맞는지 확인 후 결정한다.

## 5. 구현 순서 (승인 후)

1. AdSense 계정 > Privacy & messaging에서 유럽 규정 메시지 생성 (EEA/UK/스위스 대상).
2. 발급된 메시지 태그를 `layouts/_default/baseof.html`의 `<head>`에 추가. AdSense 스크립트보다 먼저 로드되게 배치.
3. Google Consent Mode 기본값을 EEA/UK/스위스에 `denied`로 설정하고, 동의 후 광고 요청이 나가도록 연결.
4. cookies / privacy 페이지에 동의 설정을 다시 열 수 있는 진입점 한 줄 추가.
5. EEA IP 기준 테스트(또는 Google이 제공하는 디버그 파라미터)로 배너 표시와 TCF 문자열 생성을 확인한 뒤 재제출 시점에 맞춰 배포.

## 6. 이번 PR 범위 밖 (승인·키 필요)

- AdSense 콘솔 접속과 메시지 게시 (계정 로그인 필요).
- CMP 태그 실제 삽입과 배포 (태그는 계정에서 발급).
- 유료 CMP 결제는 검토하지 않음 (비용 금지 원칙).

## 7. 출처

- Google consent management requirements for serving ads in the EEA, the UK, and Switzerland (publishers): https://support.google.com/adsense/answer/13554116
- TCF v2.3 전환 안내 (2026-03-01 마감): https://support.google.com/adsense/answer/16942036
- How the Google CMP works: https://support.google.com/adsense/answer/16918505
- About European regulations messages: https://support.google.com/admanager/answer/10076805
- Cloudflare Web Analytics 쿠키리스 공식 문구: https://www.cloudflare.com/web-analytics/
