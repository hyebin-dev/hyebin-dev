# Build My Home — 개인 기여 기록

[팀 원본 저장소](https://github.com/three-dev-team/build-my-home) · [공개 시연 영상](https://www.youtube.com/watch?v=t57Ejpxnj6k) · [낚시 구조 개발기](https://hyebin-dev.github.io/posts/build-my-home-fishing/)

## 프로젝트 소개

Build My Home은 여러 플레이어가 주사위를 굴려 보드판을 이동하고, 낚시와 무 거래 등 다양한 이벤트를 통해 재화와 아이템을 획득하며 집을 성장시키는 실시간 멀티플레이 보드게임입니다.

| 항목 | 내용 |
| --- | --- |
| 개발 기간 | 2026.01 ~ 2026.02 |
| 개발 인원 | 4명 |
| 담당 역할 | 백엔드 중심 풀스택 개발 |
| 기술 스택 | Java, Spring Boot, WebSocket/STOMP, MySQL, React |

## 담당 역할

실시간 게임 상태 관리와 이벤트별 비즈니스 로직을 구현하고, 서버에서 처리한 결과가 플레이어와 관전자 화면에 일관되게 반영되도록 프론트엔드를 연동했습니다.

특히 낚시 미니게임의 주기적인 서버 상태 전송을 제거하고 시간 기반 화면 갱신 방식으로 개선했습니다. 게임 판정과 보상 처리는 서버에서 담당하도록 유지했으며, 무파니 구매·판매 및 전원 결정 로직, Swap 교환 이벤트, 보상 서비스 분리, 중복 입력 방지 등 게임 진행의 안정성을 높이기 위한 작업을 수행했습니다.

## 핵심 기여

| 영역 | 구현 및 설계 판단 | 증빙 |
| --- | --- | --- |
| 방 목록 | 초기 REST 조회 후 STOMP 구독으로 변경 반영 | [#12](https://github.com/three-dev-team/build-my-home/pull/12) |
| 인증 | OAuth 로그인 이후 JWT를 STOMP CONNECT 헤더에 전달 | [#15](https://github.com/three-dev-team/build-my-home/pull/15) |
| 라우팅 | SPA forward에서 API·WS·정적 경로 제외 | [#27](https://github.com/three-dev-team/build-my-home/pull/27) |
| 상태 수명주기 | WAITING/PLAYING 방과 DB·메모리 불일치 상태를 주기적으로 정리 | [#42](https://github.com/three-dev-team/build-my-home/pull/42) |
| 낚시 | 서버 tick 방식에서 기준 상태·이벤트 전달과 클라이언트 화면 보간으로 전환 | [#59](https://github.com/three-dev-team/build-my-home/pull/59), [#71](https://github.com/three-dev-team/build-my-home/pull/71), [#94](https://github.com/three-dev-team/build-my-home/pull/94) |
| 입력 검증 | 턴/관전 상태 구분, 홀드 방지, 서버 연타 방지 | [#94](https://github.com/three-dev-team/build-my-home/pull/94), [#103](https://github.com/three-dev-team/build-my-home/pull/103), [#208](https://github.com/three-dev-team/build-my-home/pull/208) |
| 보상 | 턴 클라이언트만 완료 전송, RewardService 분리, 빈 Map 반환 및 초기값 방어 | [#83](https://github.com/three-dev-team/build-my-home/pull/83), [#106](https://github.com/three-dev-team/build-my-home/pull/106) |
| 무파니 | 참가자/결정자 추적, 구매·판매·썩음 규칙, 전원 결정 후 진행 | [#100](https://github.com/three-dev-team/build-my-home/pull/100) |
| Swap | INTRO→CENTER→TARGET→RESOLVED, 공통 시간 기준 룰렛, 서버 규칙 반영 | [#112](https://github.com/three-dev-team/build-my-home/pull/112) |

## 시스템 흐름 (기여 관련 개념도)

```mermaid
flowchart LR
  C[React 플레이어] -->|입력 및 REST 요청| S[Spring Boot]
  S -->|STOMP 이벤트 및 기준 시간| C
  S -->|상태 검증 및 규칙 적용| G[게임 서비스 및 방 상태]
  G <--> D[(MySQL)]
  S -->|이벤트 구독| O[관전자 화면]
```

위 그림은 개인 기여와 관련된 논리 흐름이며 실제 배포 인프라 전체를 나타내지는 않습니다. 화면 표현은 클라이언트, 판정 및 게임 규칙은 서버에 두는 방향으로 개선했습니다.

## 기술적 문제 해결

### 1. 낚시 화면과 서버 판정 분리

- 초기: 큰 물고기 진행을 서버 tick으로 업데이트했습니다 ([#59](https://github.com/three-dev-team/build-my-home/pull/59)).
- 문제: 반복 상태 전송 부담을 줄이고 화면 표현을 부드럽게 만들 필요가 있었습니다.
- 변경: 서버 tick을 제거하고, 낚시 전용 STARTED/UPDATE/RESULT/ERROR 이벤트를 분리했습니다. React는 requestAnimationFrame과 serverTimeMs 시간차 보정으로 화면을 갱신했습니다 ([#71](https://github.com/three-dev-team/build-my-home/pull/71), [#94](https://github.com/three-dev-team/build-my-home/pull/94)).
- 검증할 사항: 성공/실패 최종 판정, 지연·관전자·중복 종료 상황. 정량적인 트래픽 개선율은 별도 측정하지 않았습니다.

### 2. 중복 처리와 상태 정합성

- 낚시의 종료 guard 및 타이머 정리, 보상 완료 이벤트의 턴 클라이언트 제한, 서버 연타 방지를 적용했습니다 ([#83](https://github.com/three-dev-team/build-my-home/pull/83), [#94](https://github.com/three-dev-team/build-my-home/pull/94), [#208](https://github.com/three-dev-team/build-my-home/pull/208)).
- 보상 처리를 RewardService에 분리하여 컨트롤러가 메시지 전송을 담당하도록 했습니다 ([#106](https://github.com/three-dev-team/build-my-home/pull/106)).
- 이 조치는 해당 게임 흐름의 중복 방어이며 분산 환경에서 정확히 한 번 처리를 보장한다고 주장하지 않습니다.

### 3. 다중 사용자 상태 동기화

- 무파니: 각 참가자의 BUY/SKIP 결정을 서버에서 추적하고 전원 결정 후 턴을 진행했습니다 ([#100](https://github.com/three-dev-team/build-my-home/pull/100)).
- Swap: startAtEpochMs와 cycleMs를 공유하여 매 tick 룰렛 위치를 전송하지 않고 클라이언트가 회전을 계산하도록 구성했습니다. 실제 교환 규칙은 서버 흐름에서 적용했습니다 ([#112](https://github.com/three-dev-team/build-my-home/pull/112)).

## 한계 및 다음 개선 후보 (미구현)

- 재접속·지연·중복 종료·동시 결정 시나리오를 자동 테스트로 재현.
- 메시지 수와 지연 시간을 동일 조건에서 측정하여 구조 변경 효과 검증.
- 다중 인스턴스 확장 시 공유 상태 저장소·외부 메시지 브로커·동시성 전략 검토.
- 팀 원본 수정, 코드 재배포, 별도 이미지 사용은 팀원 협의 및 권한 확인 후 진행.

## 전체 기여 영역

**[PR별 기여 상세 및 변경 파일 전체 목록 →](build-my-home-pr-audit.md)**

아래는 대표 백엔드 기능 외에 후반 안정화와 프런트엔드 기여까지 포함한 요약입니다. 각 PR의 변경 시점과 후속 변경을 구분합니다.

| 기여 영역 | 확인된 추가 내용 | PR |
| --- | --- | --- |
| 방 목록 및 인증 | 무작위 대기방 최대 20개, 새로고침·방 생성/입장 모달, JWT/STOMP 인증과 SPA 경로 예외 | [#12](https://github.com/three-dev-team/build-my-home/pull/12), [#15](https://github.com/three-dev-team/build-my-home/pull/15), [#27](https://github.com/three-dev-team/build-my-home/pull/27), [#35](https://github.com/three-dev-team/build-my-home/pull/35) |
| 서버 수명주기 | 방 정리 스케줄러, DB·메모리 상태 정리, 낚시 이전 세션과 대기 타이머 정리 | [#42](https://github.com/three-dev-team/build-my-home/pull/42), [#197](https://github.com/three-dev-team/build-my-home/pull/197), [#221](https://github.com/three-dev-team/build-my-home/pull/221) |
| 낚시 | 초기 DTO·세션·서비스, GamePage 연동, 서버 tick 제거, 시간 기준 화면 보간, 입력 잠금, 떡밥 소모·난이도·단계 개선 | [#45](https://github.com/three-dev-team/build-my-home/pull/45), [#59](https://github.com/three-dev-team/build-my-home/pull/59), [#60](https://github.com/three-dev-team/build-my-home/pull/60), [#71](https://github.com/three-dev-team/build-my-home/pull/71), [#94](https://github.com/three-dev-team/build-my-home/pull/94), [#103](https://github.com/three-dev-team/build-my-home/pull/103), [#197](https://github.com/three-dev-team/build-my-home/pull/197), [#221](https://github.com/three-dev-team/build-my-home/pull/221) |
| 무파니 | 보드 상태, 구매·판매·전원 결정·썩음, 시세와 보유 수량 UI, 관전자 제어, 종료 예약 및 지연 조건 조정 | [#88](https://github.com/three-dev-team/build-my-home/pull/88), [#89](https://github.com/three-dev-team/build-my-home/pull/89), [#100](https://github.com/three-dev-team/build-my-home/pull/100), [#104](https://github.com/three-dev-team/build-my-home/pull/104), [#161](https://github.com/three-dev-team/build-my-home/pull/161), [#187](https://github.com/three-dev-team/build-my-home/pull/187), [#190](https://github.com/three-dev-team/build-my-home/pull/190), [#211](https://github.com/three-dev-team/build-my-home/pull/211) |
| Swap | 보드 매핑, 서버 단계와 동기화 룰렛, 집·벨·재화 교환 규칙, 플레이어와 관전자 분리 | [#109](https://github.com/three-dev-team/build-my-home/pull/109), [#112](https://github.com/three-dev-team/build-my-home/pull/112) |
| 재화·과일·아이템 보상 | RewardService 분리, 지급 요약·서버 uiStep, 관전자 동일 화면, 발견·획득·선택·완료 UI, 중복 입력·재료 판별 | [#83](https://github.com/three-dev-team/build-my-home/pull/83), [#106](https://github.com/three-dev-team/build-my-home/pull/106), [#147](https://github.com/three-dev-team/build-my-home/pull/147), [#148](https://github.com/three-dev-team/build-my-home/pull/148), [#149](https://github.com/three-dev-team/build-my-home/pull/149), [#153](https://github.com/three-dev-team/build-my-home/pull/153), [#154](https://github.com/three-dev-team/build-my-home/pull/154), [#208](https://github.com/three-dev-team/build-my-home/pull/208), [#211](https://github.com/three-dev-team/build-my-home/pull/211), [#232](https://github.com/three-dev-team/build-my-home/pull/232) |
| 집·마을회관·ATM·인벤토리 | 집 단계별 UI, 레벨·재료 데이터 정규화, 관전자 화면, 집 안 오버레이 및 상태 복귀, 대출 상한/상환 안내, 상점 아이템 표시 | [#156](https://github.com/three-dev-team/build-my-home/pull/156), [#157](https://github.com/three-dev-team/build-my-home/pull/157), [#161](https://github.com/three-dev-team/build-my-home/pull/161), [#166](https://github.com/three-dev-team/build-my-home/pull/166), [#170](https://github.com/three-dev-team/build-my-home/pull/170), [#174](https://github.com/three-dev-team/build-my-home/pull/174), [#187](https://github.com/three-dev-team/build-my-home/pull/187), [#190](https://github.com/three-dev-team/build-my-home/pull/190), [#197](https://github.com/three-dev-team/build-my-home/pull/197), [#221](https://github.com/three-dev-team/build-my-home/pull/221) |
| 공통 UI 및 보드 | 폰트·색상·캐릭터 상수, 반응형 레이아웃, DialogBox·NumberPad, 플레이어 순위/턴 순서, 한글·숫자·영문 조사, 보드 24→28칸 좌표/마커, KK 음악 | [#137](https://github.com/three-dev-team/build-my-home/pull/137), [#139](https://github.com/three-dev-team/build-my-home/pull/139), [#166](https://github.com/three-dev-team/build-my-home/pull/166), [#187](https://github.com/three-dev-team/build-my-home/pull/187), [#212](https://github.com/three-dev-team/build-my-home/pull/212), [#214](https://github.com/three-dev-team/build-my-home/pull/214), [#215](https://github.com/three-dev-team/build-my-home/pull/215), [#228](https://github.com/three-dev-team/build-my-home/pull/228), [#232](https://github.com/three-dev-team/build-my-home/pull/232) |
| 협업·안정화 | 미병합 스케줄러 초안, 구문 수정, GameWsController 병합 충돌 해결 및 서버/프런트 중복 요청 방어 | [#41](https://github.com/three-dev-team/build-my-home/pull/41), [#198](https://github.com/three-dev-team/build-my-home/pull/198), [#208](https://github.com/three-dev-team/build-my-home/pull/208), [#224](https://github.com/three-dev-team/build-my-home/pull/224) |

공통 코드·빌드 산출물·병합 충돌에 포함된 다른 팀원의 작업을 본인 단독 기능으로 세지 않습니다. #41은 미병합이며 #42와 같은 개선 과정입니다. #190의 전원 결정 후 10초 종료 예약은 #211에서 7초로 조정되었으므로 초기·후속 설계를 구분합니다.

## 개발 기록 및 증빙

작성 PR 46건(병합 45건, 미병합 종료 1건)의 [상세 변경 내역](build-my-home-pr-audit.md)과 아래 원본 PR을 통해 담당 기능과 개선 과정을 확인할 수 있습니다.



| PR | 제목 | 상태 | 병합일(UTC) |
| --- | --- | --- | --- |
| [#12](https://github.com/three-dev-team/build-my-home/pull/12) | feat(BMH-47): RoomList 초기 로드 및 실시간 방 목록 기능 구현 | 병합 | 2026-01-12 |
| [#15](https://github.com/three-dev-team/build-my-home/pull/15) | feat(BMH-47): OAuth 로그인 연동 및 RoomList 인증 기반 WS 연결 | 병합 | 2026-01-12 |
| [#27](https://github.com/three-dev-team/build-my-home/pull/27) | fix(BMH-47): SPA 라우팅 예외 처리로 /ws 납치 방지 및 환경별 경로 정리 | 병합 | 2026-01-14 |
| [#35](https://github.com/three-dev-team/build-my-home/pull/35) | feat(BMH-47): 섬 리스트 UI 적용 및 랜덤 20개 노출 추가 | 병합 | 2026-01-15 |
| [#41](https://github.com/three-dev-team/build-my-home/pull/41) | feat(BMH-47): 빈 방/오래된 방 정리 스케줄러 추가 | 종료(미병합) | — |
| [#42](https://github.com/three-dev-team/build-my-home/pull/42) | feat(BMH-47): 빈 방/오래된 방 정리 스케줄러 추가 | 병합 | 2026-01-16 |
| [#45](https://github.com/three-dev-team/build-my-home/pull/45) | feat(BMH-34): 낚시 미니 게임 | 병합 | 2026-01-16 |
| [#59](https://github.com/three-dev-team/build-my-home/pull/59) | feat(BMH-34): 낚시 미니게임 구현 및 보드 연동 | 병합 | 2026-01-20 |
| [#60](https://github.com/three-dev-team/build-my-home/pull/60) | feat(BMH-34): GamePage.jsx에 fishing 추가 | 병합 | 2026-01-20 |
| [#71](https://github.com/three-dev-team/build-my-home/pull/71) | feat(BMH-34): 낚시 미니게임 이벤트/연동 구조 정리 및 개선 | 병합 | 2026-01-21 |
| [#83](https://github.com/three-dev-team/build-my-home/pull/83) | feat(BMH-31): 인벤토리 UI 추가 및 재화/과일 칸 보상 획득/연출 흐름 구현 | 병합 | 2026-01-22 |
| [#88](https://github.com/three-dev-team/build-my-home/pull/88) | feat(BMH-217): 무 주식 칸(무파니) 추가 | 병합 | 2026-01-22 |
| [#89](https://github.com/three-dev-team/build-my-home/pull/89) | feat(BMH-217): 무 주식 칸(무파니) 추가 | 병합 | 2026-01-22 |
| [#94](https://github.com/three-dev-team/build-my-home/pull/94) | feat(BMH-34): 낚시 미니게임 이벤트/연동 구조 정리 및 개선 | 병합 | 2026-01-22 |
| [#100](https://github.com/three-dev-team/build-my-home/pull/100) | feat(BMH-217): 무파니(무 구매/판매) 이벤트 전체 기능 및 전원 결정/썩음 규칙 구현 | 병합 | 2026-01-23 |
| [#103](https://github.com/three-dev-team/build-my-home/pull/103) | feat(BMH-34): 낚시 스페이스 입력 안정화 및 홀드 치팅 방지 | 병합 | 2026-01-23 |
| [#104](https://github.com/three-dev-team/build-my-home/pull/104) | feat(BMH-217): 상단 무 시세 배너에 보유 수량/썩는 턴 안내 표시 및 가독성 개선 | 병합 | 2026-01-23 |
| [#106](https://github.com/three-dev-team/build-my-home/pull/106) | feat(BMH-31): 재화/과일 칸 보상 지급 로직 RewardService로 분리 및 안정화 | 병합 | 2026-01-24 |
| [#109](https://github.com/three-dev-team/build-my-home/pull/109) | feat(BMH-227): SWAP(몽셰르) 칸 보드 데이터 반영 및 상태 매핑 추가 | 병합 | 2026-01-24 |
| [#112](https://github.com/three-dev-team/build-my-home/pull/112) | feat(BMH-227): SWAP(몽셰르) 이벤트 전체 플로우 및 동기화 룰렛 UI 구현 | 병합 | 2026-01-25 |
| [#137](https://github.com/three-dev-team/build-my-home/pull/137) | design(game): 게임 UI 스타일/폰트 적용 및 캐릭터 경로 상수 정리 | 병합 | 2026-01-30 |
| [#139](https://github.com/three-dev-team/build-my-home/pull/139) | design(game): vw/vh 기반으로 변경 | 병합 | 2026-01-30 |
| [#147](https://github.com/three-dev-team/build-my-home/pull/147) | feat(reward): 재화·과일칸 UI 전면 개편 및 보상 플로우 통합 | 병합 | 2026-02-01 |
| [#148](https://github.com/three-dev-team/build-my-home/pull/148) | feat(item): 아이템칸 UI 전면 개편 및 보상 플로우 통합 | 병합 | 2026-02-02 |
| [#149](https://github.com/three-dev-team/build-my-home/pull/149) | fix(reward): reward 에러 수정 | 병합 | 2026-02-02 |
| [#153](https://github.com/three-dev-team/build-my-home/pull/153) | fix(reward): reward css 변경 | 병합 | 2026-02-02 |
| [#154](https://github.com/three-dev-team/build-my-home/pull/154) | design(item): item칸 화면 작업 | 병합 | 2026-02-03 |
| [#156](https://github.com/three-dev-team/build-my-home/pull/156) | fix(board): 오류 수정 | 병합 | 2026-02-03 |
| [#157](https://github.com/three-dev-team/build-my-home/pull/157) | design(house): 마을회관 페이지 | 병합 | 2026-02-03 |
| [#161](https://github.com/three-dev-team/build-my-home/pull/161) | feat(panel) : house 안에서도 열리도록 수정 | 병합 | 2026-02-03 |
| [#166](https://github.com/three-dev-team/build-my-home/pull/166) | design(house) : 마을회관 디자인 및 오류 해결 | 병합 | 2026-02-03 |
| [#170](https://github.com/three-dev-team/build-my-home/pull/170) | fix(front): 하드코딩 요소 제거 및 house 페이지 | 병합 | 2026-02-04 |
| [#174](https://github.com/three-dev-team/build-my-home/pull/174) | fix(house): 하드코딩 요소 제거 및 character 수정 | 병합 | 2026-02-04 |
| [#187](https://github.com/three-dev-team/build-my-home/pull/187) | design(radish): 무 판매 페이지 및 인벤토리 수정 | 병합 | 2026-02-05 |
| [#190](https://github.com/three-dev-team/build-my-home/pull/190) | fix(mupani): 무파니칸 디자인/백 로직 변경 | 병합 | 2026-02-05 |
| [#197](https://github.com/three-dev-team/build-my-home/pull/197) | fix(design): 세부사항 디자인 및 오류 개선 | 병합 | 2026-02-06 |
| [#198](https://github.com/three-dev-team/build-my-home/pull/198) | fix | 병합 | 2026-02-06 |
| [#208](https://github.com/three-dev-team/build-my-home/pull/208) | fix(BMH-272): 캐릭터 사라짐 현상 해결 및 연타 방지 서버 로직 구성 | 병합 | 2026-02-07 |
| [#211](https://github.com/three-dev-team/build-my-home/pull/211) | fix(BMH-272): 아이템칸 캐릭터 사라짐 보충 해결 및 오류 해결 | 병합 | 2026-02-08 |
| [#212](https://github.com/three-dev-team/build-my-home/pull/212) | feat(front): 한글 조사 자동 선택 유틸 추가 | 병합 | 2026-02-08 |
| [#214](https://github.com/three-dev-team/build-my-home/pull/214) | refactor(front): josa 유틸 위치 이동 및 import 경로 정리 | 병합 | 2026-02-08 |
| [#215](https://github.com/three-dev-team/build-my-home/pull/215) | feat(front): 닉네임 조사 처리 적용 | 병합 | 2026-02-08 |
| [#221](https://github.com/three-dev-team/build-my-home/pull/221) | feat(BMH-34): 낚시칸 디자인 및 인벤토리 상점 아이템 추가 | 병합 | 2026-02-08 |
| [#224](https://github.com/three-dev-team/build-my-home/pull/224) | fix(merge): 충돌 오류 해결 | 병합 | 2026-02-09 |
| [#228](https://github.com/three-dev-team/build-my-home/pull/228) | design(board): 보드판 좌표 계산 및 플레이어 마커 위치 조정 | 병합 | 2026-02-09 |
| [#232](https://github.com/three-dev-team/build-my-home/pull/232) | fix(front): 오류 개선 | 병합 | 2026-02-09 |
