# Build My Home — 전체 개인 PR 기여 검증 기록

[개인 포트폴리오 요약](build-my-home-portfolio.md) · [팀 원본 저장소](https://github.com/three-dev-team/build-my-home)

## 검증 범위와 해석 기준

- 2026-12-15 기준 공개 팀 저장소에서 `author:hyebin-dev` 조건의 PR **46건**을 조회했습니다. 검색 결과의 전체 개수와 조회 목록이 일치하며, **46건 모두 unified diff를 조회**하여 변경 파일과 코드 변경을 확인했습니다.
- 병합 45건, 미병합 종료 1건(#41). 팀 전체 PR 235건 중 작성 PR 비중은 46/235 = 19.6%, 전체 병합 PR 200건 중 본인 작성 병합 PR 비중은 45/200 = 22.5%입니다. [본인 PR](https://github.com/three-dev-team/build-my-home/pulls?q=is%3Apr+author%3Ahyebin-dev) · [전체 병합 PR](https://github.com/three-dev-team/build-my-home/pulls?q=is%3Apr+is%3Amerged)
- 위 수치는 **PR 건수 비중**입니다. 작업량·난이도·설계·팀 협업까지 반영하는 개인 기여율은 아닙니다. PR 작성자와 변경 범위를 확인했으나 PR 내부 모든 커밋/라인의 단독 작성 여부까지 증명하지 않습니다. 병합 충돌, 공통 코드 및 빌드 산출물, 리소스는 독립적인 신규 기능으로 세지 않습니다.
- 아래는 PR별 시점의 변경입니다. 후속 PR에서 수정·삭제·통합된 코드를 최신 구현과 혼동하지 않도록 합니다. 실행·성능·보안 검증 완료를 뜻하지 않습니다. 팀 소스 복제 없이 원본 PR 링크와 요약만 제공합니다.

## 기여 영역 지도

| 영역 | PR |
| --- | --- |
| 실시간 방 목록·OAuth2/JWT·SPA 경로·방 수명주기 | [#12](https://github.com/three-dev-team/build-my-home/pull/12), [#15](https://github.com/three-dev-team/build-my-home/pull/15), [#27](https://github.com/three-dev-team/build-my-home/pull/27), [#35](https://github.com/three-dev-team/build-my-home/pull/35), [#41](https://github.com/three-dev-team/build-my-home/pull/41), [#42](https://github.com/three-dev-team/build-my-home/pull/42) |
| 낚시 게임 서버 판정·시간 동기화·입력 제어·떡밥·세션 | [#45](https://github.com/three-dev-team/build-my-home/pull/45), [#59](https://github.com/three-dev-team/build-my-home/pull/59), [#60](https://github.com/three-dev-team/build-my-home/pull/60), [#71](https://github.com/three-dev-team/build-my-home/pull/71), [#94](https://github.com/three-dev-team/build-my-home/pull/94), [#103](https://github.com/three-dev-team/build-my-home/pull/103), [#197](https://github.com/three-dev-team/build-my-home/pull/197), [#221](https://github.com/three-dev-team/build-my-home/pull/221) |
| 무파니 구매·판매·전원 결정·썩음·관전 | [#88](https://github.com/three-dev-team/build-my-home/pull/88), [#89](https://github.com/three-dev-team/build-my-home/pull/89), [#100](https://github.com/three-dev-team/build-my-home/pull/100), [#104](https://github.com/three-dev-team/build-my-home/pull/104), [#161](https://github.com/three-dev-team/build-my-home/pull/161), [#187](https://github.com/three-dev-team/build-my-home/pull/187), [#190](https://github.com/three-dev-team/build-my-home/pull/190), [#197](https://github.com/three-dev-team/build-my-home/pull/197), [#211](https://github.com/three-dev-team/build-my-home/pull/211) |
| Swap 보드·세션·룰렛·교환 규칙 | [#109](https://github.com/three-dev-team/build-my-home/pull/109), [#112](https://github.com/three-dev-team/build-my-home/pull/112), [#224](https://github.com/three-dev-team/build-my-home/pull/224) |
| 보상·아이템·인벤토리·서버 UI 단계 | [#83](https://github.com/three-dev-team/build-my-home/pull/83), [#106](https://github.com/three-dev-team/build-my-home/pull/106), [#147](https://github.com/three-dev-team/build-my-home/pull/147), [#148](https://github.com/three-dev-team/build-my-home/pull/148), [#149](https://github.com/three-dev-team/build-my-home/pull/149), [#153](https://github.com/three-dev-team/build-my-home/pull/153), [#154](https://github.com/three-dev-team/build-my-home/pull/154), [#166](https://github.com/three-dev-team/build-my-home/pull/166), [#187](https://github.com/three-dev-team/build-my-home/pull/187), [#208](https://github.com/three-dev-team/build-my-home/pull/208), [#211](https://github.com/three-dev-team/build-my-home/pull/211), [#221](https://github.com/three-dev-team/build-my-home/pull/221), [#232](https://github.com/three-dev-team/build-my-home/pull/232) |
| 집·마을회관·ATM·대출·상태 복귀 | [#156](https://github.com/three-dev-team/build-my-home/pull/156), [#157](https://github.com/three-dev-team/build-my-home/pull/157), [#161](https://github.com/three-dev-team/build-my-home/pull/161), [#166](https://github.com/three-dev-team/build-my-home/pull/166), [#170](https://github.com/three-dev-team/build-my-home/pull/170), [#174](https://github.com/three-dev-team/build-my-home/pull/174), [#187](https://github.com/three-dev-team/build-my-home/pull/187), [#190](https://github.com/three-dev-team/build-my-home/pull/190), [#197](https://github.com/three-dev-team/build-my-home/pull/197), [#208](https://github.com/three-dev-team/build-my-home/pull/208), [#211](https://github.com/three-dev-team/build-my-home/pull/211) |
| 공통 UI·반응형·문구·보드 좌표·KK | [#137](https://github.com/three-dev-team/build-my-home/pull/137), [#139](https://github.com/three-dev-team/build-my-home/pull/139), [#154](https://github.com/three-dev-team/build-my-home/pull/154), [#156](https://github.com/three-dev-team/build-my-home/pull/156), [#157](https://github.com/three-dev-team/build-my-home/pull/157), [#212](https://github.com/three-dev-team/build-my-home/pull/212), [#214](https://github.com/three-dev-team/build-my-home/pull/214), [#215](https://github.com/three-dev-team/build-my-home/pull/215), [#228](https://github.com/three-dev-team/build-my-home/pull/228), [#232](https://github.com/three-dev-team/build-my-home/pull/232) |
| 안정화·서버 반복 입력·병합 충돌 | [#198](https://github.com/three-dev-team/build-my-home/pull/198), [#208](https://github.com/three-dev-team/build-my-home/pull/208), [#211](https://github.com/three-dev-team/build-my-home/pull/211), [#224](https://github.com/three-dev-team/build-my-home/pull/224) |

같은 PR은 여러 영역에 걸칠 수 있습니다. 아래 상세 목록은 PR 번호 순서이며 46건을 한 번씩만 기록합니다.

## 전체 PR 상세 (46/46)

### [#12](https://github.com/three-dev-team/build-my-home/pull/12) · feat(BMH-47): RoomList 초기 로드 및 실시간 방 목록 기능 구현

- 분류: 실시간 방 목록 · REST/WS
- 상태: 병합 2026-01-12 · 작성자: `hyebin-dev`
- 확인한 변경: 방 조회 REST, 생성·입장·퇴장 요청 DTO 및 이벤트, RoomListRegistry/Service/WsController와 RoomList UI 연동. 초기 조회 후 ROOMS_SNAPSHOT 구독, 모달 확인 후 요청 및 입장 라우팅. 초기 인증 설정과 프런트 빌드 산출물도 변경 범위에 포함.
- 변경 파일: diff 기준 21개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/12/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `.idea/misc.xml `
- `backend/src/main/java/com/buildmyhome/common/config/WebSocketConfig.java `
- `backend/src/main/java/com/buildmyhome/common/controller/HomeController.java `
- `backend/src/main/java/com/buildmyhome/room/repository/RoomRepository.java `
- `backend/src/main/java/com/buildmyhome/roomlist/controller/RoomListController.java `
- `backend/src/main/java/com/buildmyhome/roomlist/dto/CreateRoomRequest.java `
- `backend/src/main/java/com/buildmyhome/roomlist/dto/JoinRoomRequest.java `
- `backend/src/main/java/com/buildmyhome/roomlist/dto/LeaveRoomRequest.java `
- `backend/src/main/java/com/buildmyhome/roomlist/dto/RoomCreatedEvent.java `
- `backend/src/main/java/com/buildmyhome/roomlist/dto/RoomListResponse.java `
- `backend/src/main/java/com/buildmyhome/roomlist/dto/RoomsSnapshot.java `
- `backend/src/main/java/com/buildmyhome/roomlist/registry/RoomListRegistry.java `
- `backend/src/main/java/com/buildmyhome/roomlist/service/RoomListService.java `
- `backend/src/main/java/com/buildmyhome/roomlist/ws/RoomListWsController.java `
- `backend/src/main/resources/static/assets/index-CTmbBfZT.css `
- `backend/src/main/resources/static/assets/index-z_ro-q-l.js `
- `frontend/package-lock.json `
- `frontend/package.json `
- `frontend/src/App.jsx `
- `frontend/src/pages/RoomList.jsx `
- `frontend/vite.config.js `

</details>

### [#15](https://github.com/three-dev-team/build-my-home/pull/15) · feat(BMH-47): OAuth 로그인 연동 및 RoomList 인증 기반 WS 연결

- 분류: 인증 · 로그인
- 상태: 병합 2026-01-12 · 작성자: `hyebin-dev`
- 확인한 변경: OAuth2 리다이렉트 처리와 세션 저장, JWT를 STOMP CONNECT 헤더에 전달하는 인증 인터셉터 및 SecurityConfig/WebSocketConfig 변경. 로그인·가입·마이페이지·방 목록 화면 연동. 인증 시스템 전체를 단독 구축했다고 해석하지 않음.
- 변경 파일: diff 기준 19개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/15/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/common/config/SecurityConfig.java `
- `backend/src/main/java/com/buildmyhome/common/config/WebSocketConfig.java `
- `backend/src/main/java/com/buildmyhome/common/security/handler/OAuth2SuccessHandler.java `
- `backend/src/main/java/com/buildmyhome/common/websocket/WebSocketAuthChannelInterceptor.java `
- `backend/src/main/java/com/buildmyhome/room/entity/Room.java `
- `backend/src/main/java/com/buildmyhome/roomlist/ws/RoomListWsController.java `
- `backend/src/main/resources/static/assets/index-BvEnZ6df.css `
- `backend/src/main/resources/static/assets/index-COmo0tpK.js `
- `backend/src/main/resources/static/assets/index-CTmbBfZT.css `
- `backend/src/main/resources/static/assets/index-z_ro-q-l.js `
- `backend/src/main/resources/static/index.html `
- `frontend/src/App.jsx `
- `frontend/src/pages/Home.jsx `
- `frontend/src/pages/Join.jsx `
- `frontend/src/pages/Login.jsx `
- `frontend/src/pages/MyPage.jsx `
- `frontend/src/pages/OAuth2RedirectHandler.jsx `
- `frontend/src/pages/RoomList.jsx `
- `frontend/vite.config.js `

</details>

### [#27](https://github.com/three-dev-team/build-my-home/pull/27) · fix(BMH-47): SPA 라우팅 예외 처리로 /ws 납치 방지 및 환경별 경로 정리

- 분류: 인증 · SPA 라우팅
- 상태: 병합 2026-01-14 · 작성자: `hyebin-dev`
- 확인한 변경: HomeController의 SPA forward에서 /ws·/api·정적 리소스를 제외, JWT 필터의 WS 경로 처리 및 환경별 프런트 URL/프록시 설정 정리. memberApi/ws.js 및 로그인·캐릭터·방 화면 연동.
- 변경 파일: diff 기준 14개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/27/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/common/config/SecurityConfig.java `
- `backend/src/main/java/com/buildmyhome/common/config/WebConfig.java `
- `backend/src/main/java/com/buildmyhome/common/controller/HomeController.java `
- `backend/src/main/java/com/buildmyhome/common/jwt/JwtAuthenticationFilter.java `
- `backend/src/main/java/com/buildmyhome/common/security/handler/OAuth2SuccessHandler.java `
- `backend/src/main/resources/application.yaml `
- `frontend/src/api/memberApi.js `
- `frontend/src/pages/CharacterSelect.jsx `
- `frontend/src/pages/Login.jsx `
- `frontend/src/pages/MyPage.jsx `
- `frontend/src/pages/Room.jsx `
- `frontend/src/pages/RoomList.jsx `
- `frontend/src/utils/ws.js `
- `frontend/vite.config.js `

</details>

### [#35](https://github.com/three-dev-team/build-my-home/pull/35) · feat(BMH-47): 섬 리스트 UI 적용 및 랜덤 20개 노출 추가

- 분류: 방 목록 · UX
- 상태: 병합 2026-01-15 · 작성자: `hyebin-dev`
- 확인한 변경: 대기 중 방 무작위 최대 20개 조회, 섬 목록 및 새로고침·생성/입장 모달 UI, 방 플레이어 조회와 방 서비스 관련 코드 변경.
- 변경 파일: diff 기준 7개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/35/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/room/controller/RoomController.java `
- `backend/src/main/java/com/buildmyhome/room/controller/RoomWsController.java `
- `backend/src/main/java/com/buildmyhome/room/entity/Room.java `
- `backend/src/main/java/com/buildmyhome/room/repository/RoomRepository.java `
- `backend/src/main/java/com/buildmyhome/roomlist/service/RoomListService.java `
- `backend/src/main/java/com/buildmyhome/roomlist/ws/RoomListWsController.java `
- `frontend/src/pages/room/RoomList.jsx `

</details>

### [#41](https://github.com/three-dev-team/build-my-home/pull/41) · feat(BMH-47): 빈 방/오래된 방 정리 스케줄러 추가

- 분류: 방 상태 정리 · 미병합
- 상태: 종료(미병합) · 작성자: `hyebin-dev`
- 확인한 변경: DB 및 메모리의 고아 방 상태 정리 스케줄러 초안. 기본 1분 주기 설정이 포함되었으나 미병합이므로 최종 반영으로 집계하지 않음. #42와 같은 개선 흐름.
- 변경 파일: diff 기준 3개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/41/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/BackendApplication.java `
- `backend/src/main/java/com/buildmyhome/room/repository/RoomRepository.java `
- `backend/src/main/java/com/buildmyhome/roomlist/scheduler/RoomCleanupScheduler.java `

</details>

### [#42](https://github.com/three-dev-team/build-my-home/pull/42) · feat(BMH-47): 빈 방/오래된 방 정리 스케줄러 추가

- 분류: 방 상태 정리 · 스케줄러
- 상태: 병합 2026-01-16 · 작성자: `hyebin-dev`
- 확인한 변경: 스케줄러 활성화 및 WAITING/PLAYING 조회, 고아 방·빈 방·오래된 방 정리 및 로그. fixedDelay 600000ms(10분), WAITING 2시간 및 PLAYING 12시간 기준의 정리 조건 확인.
- 변경 파일: diff 기준 3개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/42/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/BackendApplication.java `
- `backend/src/main/java/com/buildmyhome/room/repository/RoomRepository.java `
- `backend/src/main/java/com/buildmyhome/roomlist/scheduler/RoomCleanupScheduler.java `

</details>

### [#45](https://github.com/three-dev-team/build-my-home/pull/45) · feat(BMH-34): 낚시 미니 게임

- 분류: 낚시 · 서버 초기 구현
- 상태: 병합 2026-01-16 · 작성자: `hyebin-dev`
- 확인한 변경: FishingActionRequest, StartFishingRequest, 시작/갱신/결과/오류 DTO, FishingHandler·Session·Policy·Service·WsController 추가. 낚시 세션과 입력·결과·보상 메시지 초기 구조.
- 변경 파일: diff 기준 11개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/45/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/fishing/dto/FishingActionRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventErrorMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventResultMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventStartedMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventUpdateMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/StartFishingRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/handler/FishingHandler.java `
- `backend/src/main/java/com/buildmyhome/fishing/model/FishingSession.java `
- `backend/src/main/java/com/buildmyhome/fishing/policy/FishingPolicy.java `
- `backend/src/main/java/com/buildmyhome/fishing/service/FishingService.java `
- `backend/src/main/java/com/buildmyhome/fishing/ws/FishingWsController.java `

</details>

### [#59](https://github.com/three-dev-team/build-my-home/pull/59) · feat(BMH-34): 낚시 미니게임 구현 및 보드 연동

- 분류: 낚시 · 풀스택 연동
- 상태: 병합 2026-01-20 · 작성자: `hyebin-dev`
- 확인한 변경: 소·중·대 물고기 판정, LARGE tick 기반 릴링, 서버 이벤트 및 UI 연동. DevControls·Fishing·GamePage·CSS와 시각 리소스 작업.
- 변경 파일: diff 기준 32개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/59/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/fishing/dto/FishingActionRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventErrorMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventResultMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventStartedMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventUpdateMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/StartFishingRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/handler/FishingHandler.java `
- `backend/src/main/java/com/buildmyhome/fishing/model/FishingSession.java `
- `backend/src/main/java/com/buildmyhome/fishing/policy/FishingPolicy.java `
- `backend/src/main/java/com/buildmyhome/fishing/service/FishingService.java `
- `backend/src/main/java/com/buildmyhome/fishing/ws/FishingWsController.java `
- `frontend/public/images/fishing/Lfish_panel.webp `
- `frontend/public/images/fishing/Lfish_tension_icon.webp `
- `frontend/public/images/fishing/S_Mfish_panel.webp `
- `frontend/public/images/fishing/bar_frame.webp `
- `frontend/public/images/fishing/bg.webp `
- `frontend/public/images/fishing/bobber.webp `
- `frontend/public/images/fishing/character.webp `
- `frontend/public/images/fishing/fail_fishing.webp `
- `frontend/public/images/fishing/fish.webp `
- `frontend/public/images/fishing/fish_shadow.png `
- `frontend/public/images/fishing/fishing_bg.webp `
- `frontend/public/images/fishing/gauge_base.webp `
- `frontend/public/images/fishing/gauge_success.webp `
- `frontend/public/images/fishing/progress.webp `
- `frontend/public/images/fishing/ripple.webp `
- `frontend/public/images/fishing/splash.webp `
- `frontend/public/images/fishing/success_fishing.webp `
- `frontend/src/pages/game/DevControls.jsx `
- `frontend/src/pages/game/Fishing.jsx `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/css/Fishing.css `

</details>

### [#60](https://github.com/three-dev-team/build-my-home/pull/60) · feat(BMH-34): GamePage.jsx에 fishing 추가

- 분류: 낚시 · GamePage
- 상태: 병합 2026-01-20 · 작성자: `hyebin-dev`
- 확인한 변경: GamePage에서 Fishing 컴포넌트 연결 및 ROOM_EVENT_* 또는 ERROR 메시지를 일반 게임 상태와 분리하는 처리.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/60/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/pages/game/GamePage.jsx `

</details>

### [#71](https://github.com/three-dev-team/build-my-home/pull/71) · feat(BMH-34): 낚시 미니게임 이벤트/연동 구조 정리 및 개선

- 분류: 낚시 · 구조 개선
- 상태: 병합 2026-01-21 · 작성자: `hyebin-dev`
- 확인한 변경: FishingEventMessage 통합, 별도 FishingWsController 제거 및 GameWsController 이관, 주기적 tick 제거, 난이도·게이지 시간/상태 설정 정리, 보드 진입과 UI 연동.
- 변경 파일: diff 기준 20개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/71/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/fishing/dto/FishingActionRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/FishingEventMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventErrorMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventResultMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventStartedMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/RoomEventUpdateMessage.java `
- `backend/src/main/java/com/buildmyhome/fishing/dto/StartFishingRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/handler/FishingHandler.java `
- `backend/src/main/java/com/buildmyhome/fishing/model/FishingSession.java `
- `backend/src/main/java/com/buildmyhome/fishing/policy/FishingPolicy.java `
- `backend/src/main/java/com/buildmyhome/fishing/service/FishingService.java `
- `backend/src/main/java/com/buildmyhome/fishing/ws/FishingWsController.java `
- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `frontend/public/images/fishing/Lfish_success.webp `
- `frontend/public/images/fishing/justin_intro.webp `
- `frontend/public/images/fishing/justin_start.webp `
- `frontend/src/pages/game/Fishing.jsx `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/css/Fishing.css `

</details>

### [#83](https://github.com/three-dev-team/build-my-home/pull/83) · feat(BMH-31): 인벤토리 UI 추가 및 재화/과일 칸 보상 획득/연출 흐름 구현

- 분류: 보상 · 인벤토리
- 상태: 병합 2026-01-22 · 작성자: `hyebin-dev`
- 확인한 변경: GameMessage의 gainedResources/gainedHarvests, 이동 완료 보상 이벤트, 인벤토리 오버레이와 턴/상태 제한, RewardDrop 연출. 턴 클라이언트만 완료 이벤트 전송하도록 중복 방어.
- 변경 파일: diff 기준 33개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/83/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `.idea/compiler.xml `
- `.idea/modules.xml `
- `.idea/modules/com.buildmyhome.backend.main.iml `
- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameMessage.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `frontend/public/images/RewardCharater.webp `
- `frontend/public/images/inventory/APPLE.webp `
- `frontend/public/images/inventory/BRICK.webp `
- `frontend/public/images/inventory/CHERRY.webp `
- `frontend/public/images/inventory/CLAY.webp `
- `frontend/public/images/inventory/CLOTH.webp `
- `frontend/public/images/inventory/CUSTOM_DICE.webp `
- `frontend/public/images/inventory/DOUBLE_DICE.webp `
- `frontend/public/images/inventory/FISH_LARGE.webp `
- `frontend/public/images/inventory/FISH_MEDIUM.webp `
- `frontend/public/images/inventory/FISH_SMALL.webp `
- `frontend/public/images/inventory/FLOORING.webp `
- `frontend/public/images/inventory/GOLD_DICE.webp `
- `frontend/public/images/inventory/GOLD_MIRROR.webp `
- `frontend/public/images/inventory/GOLD_PIPE.webp `
- `frontend/public/images/inventory/IRON.webp `
- `frontend/public/images/inventory/MIRROR.webp `
- `frontend/public/images/inventory/ORANGE.webp `
- `frontend/public/images/inventory/PEACH.webp `
- `frontend/public/images/inventory/PEAR.webp `
- `frontend/public/images/inventory/PIPE.webp `
- `frontend/public/images/inventory/WALLPAPER.webp `
- `frontend/public/images/inventory/WOOD.webp `
- `frontend/public/images/inventory/inventory.webp `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Inventory.jsx `
- `frontend/src/pages/game/RewardDrop.jsx `

</details>

### [#88](https://github.com/three-dev-team/build-my-home/pull/88) · feat(BMH-217): 무 주식 칸(무파니) 추가

- 분류: 무파니 · 상태 매핑
- 상태: 병합 2026-01-22 · 작성자: `hyebin-dev`
- 확인한 변경: TileType.MUPANI와 WAITING_MUPANI 추가 및 프런트 boardData의 21번 칸 변경.
- 변경 파일: diff 기준 3개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/88/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/constants/TileType.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `frontend/src/constants/boardData.js `

</details>

### [#89](https://github.com/three-dev-team/build-my-home/pull/89) · feat(BMH-217): 무 주식 칸(무파니) 추가

- 분류: 무파니 · 보드 매핑
- 상태: 병합 2026-01-22 · 작성자: `hyebin-dev`
- 확인한 변경: 백엔드 BoardData의 21번 칸을 MUPANI로 반영.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/89/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/constants/BoardData.java `

</details>

### [#94](https://github.com/three-dev-team/build-my-home/pull/94) · feat(BMH-34): 낚시 미니게임 이벤트/연동 구조 정리 및 개선

- 분류: 낚시 · 동기화/입력
- 상태: 병합 2026-01-22 · 작성자: `hyebin-dev`
- 확인한 변경: 전용 낚시 이벤트와 전체 GameState 분리, serverTimeMs 시간차 보정 및 클라이언트 rAF 표시 개선, 현재 턴/관전자 입력 제한, 홀드 입력과 중복 종료 방어, FishingService 및 UI 변경.
- 변경 파일: diff 기준 4개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/94/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/fishing/service/FishingService.java `
- `frontend/src/pages/game/Fishing.jsx `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/css/Fishing.css `

</details>

### [#100](https://github.com/three-dev-team/build-my-home/pull/100) · feat(BMH-217): 무파니(무 구매/판매) 이벤트 전체 기능 및 전원 결정/썩음 규칙 구현

- 분류: 무파니 · 비즈니스 로직
- 상태: 병합 2026-01-23 · 작성자: `hyebin-dev`
- 확인한 변경: 구매/건너뛰기, 참가자별 결정 추적, 전원 결정 시 진행, 무 수량·가격·벨 검증 및 판매, 라운드 기준 썩음/소멸 규칙, 방 단위 세션 및 WS 브로드캐스트. MupaniService/Impl과 GamePlayerState·GameState·UI 변경. 후속 PR에서 종료 지연 정책 변경.
- 변경 파일: diff 기준 14개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/100/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameMessage.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GamePlayerState.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameState.java `
- `backend/src/main/java/com/buildmyhome/mupani/service/MupaniService.java `
- `backend/src/main/java/com/buildmyhome/mupani/service/MupaniServiceImpl.java `
- `frontend/public/images/mupani/EndRadish.webp `
- `frontend/public/images/mupani/MupaniEnd.webp `
- `frontend/public/images/mupani/MupaniIntro.webp `
- `frontend/public/images/mupani/radish.webp `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/House.jsx `
- `frontend/src/pages/game/Mupani.jsx `
- `frontend/src/pages/game/css/Mupani.css `

</details>

### [#103](https://github.com/three-dev-team/build-my-home/pull/103) · feat(BMH-34): 낚시 스페이스 입력 안정화 및 홀드 치팅 방지

- 분류: 낚시 · 키 입력
- 상태: 병합 2026-01-23 · 작성자: `hyebin-dev`
- 확인한 변경: Space keydown capture, code/key 병행 판별, keyup/blur에서 입력 잠금 해제, 관전·결과 등 비조작 상태 분기. 키 홀드 반복 입력 방어.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/103/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/pages/game/Fishing.jsx `

</details>

### [#104](https://github.com/three-dev-team/build-my-home/pull/104) · feat(BMH-217): 상단 무 시세 배너에 보유 수량/썩는 턴 안내 표시 및 가독성 개선

- 분류: 무파니 · 시세 배너
- 상태: 병합 2026-01-23 · 작성자: `hyebin-dev`
- 확인한 변경: 본인 무 보유 수량과 현재 라운드 기준 썩음 예정 안내 문구, 배너 가독성 보완.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/104/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/pages/game/GamePage.jsx `

</details>

### [#106](https://github.com/three-dev-team/build-my-home/pull/106) · feat(BMH-31): 재화/과일 칸 보상 지급 로직 RewardService로 분리 및 안정화

- 분류: 보상 · 서비스 분리
- 상태: 병합 2026-01-24 · 작성자: `hyebin-dev`
- 확인한 변경: RewardService로 재화/과일 지급 책임 이동, 지급 결과 Map 형태 통일, 빈 Map 반환 및 초기값 getOrDefault 방어. GameWsController의 서비스 호출/메시지 전달 책임 정리.
- 변경 파일: diff 기준 2개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/106/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/reward/service/RewardService.java `

</details>

### [#109](https://github.com/three-dev-team/build-my-home/pull/109) · feat(BMH-227): SWAP(몽셰르) 칸 보드 데이터 반영 및 상태 매핑 추가

- 분류: Swap · 보드/상태
- 상태: 병합 2026-01-24 · 작성자: `hyebin-dev`
- 확인한 변경: 서버 BoardData·TileType·GameStatus와 프런트 boardData에서 18번 칸을 SWAP/WAITING_SWAP으로 연결.
- 변경 파일: diff 기준 4개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/109/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/constants/BoardData.java `
- `backend/src/main/java/com/buildmyhome/game/constants/TileType.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `frontend/src/constants/boardData.js `

</details>

### [#112](https://github.com/three-dev-team/build-my-home/pull/112) · feat(BMH-227): SWAP(몽셰르) 이벤트 전체 플로우 및 동기화 룰렛 UI 구현

- 분류: Swap · 풀스택
- 상태: 병합 2026-01-25 · 작성자: `hyebin-dev`
- 확인한 변경: SwapService/Impl의 방 세션 및 INTRO→CENTER→TARGET→RESOLVED 단계, SWAP_STAGE/RESULT payload 전달. startAtEpochMs/cycleMs 기반 룰렛 위치 계산, 집/벨/재화 교환 및 대체/대출 규칙, 관전자 읽기 전용 UI와 턴 클라이언트 완료 이벤트.
- 변경 파일: diff 기준 12개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/112/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/swap/service/SwapService.java `
- `backend/src/main/java/com/buildmyhome/swap/service/SwapServiceImpl.java `
- `frontend/public/images/swap/apple_poster.webp `
- `frontend/public/images/swap/bingti_poster.webp `
- `frontend/public/images/swap/maple_poster.webp `
- `frontend/public/images/swap/michel_poster.webp `
- `frontend/public/images/swap/swap_back.png `
- `frontend/public/images/swap/swap_intro.png `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Swap.jsx `
- `frontend/src/pages/game/css/Swap.css `

</details>

### [#137](https://github.com/three-dev-team/build-my-home/pull/137) · design(game): 게임 UI 스타일/폰트 적용 및 캐릭터 경로 상수 정리

- 분류: 게임 UI · 공통 리소스
- 상태: 병합 2026-01-30 · 작성자: `hyebin-dev`
- 확인한 변경: GamePage 및 플레이어 상태/액션/턴 패널, CircleBlackout, 폰트·CSS 레이아웃 및 characters.js 공통 이미지 경로 생성 방식 정리.
- 변경 파일: diff 기준 28개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/137/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/fonts/Formula1-Bold_web_0.ttf `
- `frontend/public/images/board/btn-remote-atm.webp `
- `frontend/public/images/board/btn-remote-dice.webp `
- `frontend/public/images/board/btn-remote-inventory.webp `
- `frontend/public/images/board/btn-remote-item.webp `
- `frontend/public/images/board/btn-remote-mupani.webp `
- `frontend/public/images/board/btn-remote-naugul.webp `
- `frontend/public/images/board/house_1.webp `
- `frontend/public/images/board/house_2.webp `
- `frontend/public/images/board/icon-bell.png `
- `frontend/public/images/board/icon-loan.png `
- `frontend/public/images/board/icon-mupani.png `
- `frontend/public/images/board/land.webp `
- `frontend/public/images/board/tent.webp `
- `frontend/public/images/board/ui-remote-lte.svg `
- `frontend/public/images/common/icon-loading.png `
- `frontend/public/images/common/loading.webp `
- `frontend/src/components/common/CircleBlackout.jsx `
- `frontend/src/constants/characters.js `
- `frontend/src/index.css `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/PlayerActionPanel.jsx `
- `frontend/src/pages/game/PlayerStatusPanel.jsx `
- `frontend/src/pages/game/TurnCharacterPanel.jsx `
- `frontend/src/pages/game/TurnCounter.jsx `
- `frontend/src/pages/game/css/GamePage.css `
- `frontend/src/pages/game/css/PlayerActionPanel.css `
- `frontend/src/pages/game/css/PlayerStatusPanel.css `

</details>

### [#139](https://github.com/three-dev-team/build-my-home/pull/139) · design(game): vw/vh 기반으로 변경

- 분류: 게임 UI · 반응형
- 상태: 병합 2026-01-30 · 작성자: `hyebin-dev`
- 확인한 변경: TurnCounter의 rem 중심 계산을 1920×1080 기준 vw/vh 계산으로 변경.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/139/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/pages/game/TurnCounter.jsx `

</details>

### [#147](https://github.com/three-dev-team/build-my-home/pull/147) · feat(reward): 재화·과일칸 UI 전면 개편 및 보상 플로우 통합

- 분류: 재화·과일 보상 · 단계 동기화
- 상태: 병합 2026-02-01 · 작성자: `hyebin-dev`
- 확인한 변경: GatherFlowService 및 GATHER_CONFIRM/GATHER_NEXT, 서버 uiStep 기반 발견/획득/완료 화면, 관전자 보상 화면 동기화. Subtitle·InstructionText·useSpaceKey·보상/아이템 상수·캐릭터 리소스 작업.
- 변경 파일: diff 기준 84개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/147/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `backend/src/main/java/com/buildmyhome/game/dto/ItemType.java `
- `backend/src/main/java/com/buildmyhome/reward/service/GatherFlowService.java `
- `frontend/public/images/board/btn-remote-atm.webp `
- `frontend/public/images/board/btn-remote-dice.webp `
- `frontend/public/images/board/btn-remote-inventory.webp `
- `frontend/public/images/board/btn-remote-item.webp `
- `frontend/public/images/board/btn-remote-mupani.webp `
- `frontend/public/images/board/btn-remote-naugul.webp `
- `frontend/public/images/board/house_1.webp `
- `frontend/public/images/board/house_2.webp `
- `frontend/public/images/board/icon-bell.webp `
- `frontend/public/images/board/icon-loan.png `
- `frontend/public/images/board/icon-loan.webp `
- `frontend/public/images/board/icon-mupani.png `
- `frontend/public/images/board/icon-mupani.webp `
- `frontend/public/images/board/land.webp `
- `frontend/public/images/board/tent.webp `
- `frontend/public/images/character/bingti_basic.webp `
- `frontend/public/images/character/char-apple-delivery.webp `
- `frontend/public/images/character/char-apple-happy.webp `
- `frontend/public/images/character/char-bboyami-delivery.webp `
- `frontend/public/images/character/char-bingti-delivery.webp `
- `frontend/public/images/character/char-bingti-happy.webp `
- `frontend/public/images/character/char-maple-delivery.webp `
- `frontend/public/images/character/char-maple-happy.webp `
- `frontend/public/images/character/char-michel-delivery.webp `
- `frontend/public/images/character/char-michel-happy.webp `
- `frontend/public/images/item/bg-itemtile.webp `
- `frontend/public/images/item/item-custom_dice.webp `
- `frontend/public/images/item/item-dorumuk.webp `
- `frontend/public/images/item/item-double_dice.webp `
- `frontend/public/images/item/item-drop-bg.jpeg `
- `frontend/public/images/item/item-fishing_chance.webp `
- `frontend/public/images/item/item-gold_dice.webp `
- `frontend/public/images/item/item-kk_ticket.webp `
- `frontend/public/images/item/item-mirror.webp `
- `frontend/public/images/item/item-pipe.webp `
- `frontend/public/images/item/item-tarantula.webp `
- `frontend/public/images/item/item-watering.webp `
- `frontend/public/images/item/pipe.webp `
- `frontend/public/images/reward/bg-fruit.webp `
- `frontend/public/images/reward/bg-resource.webp `
- `frontend/public/images/reward/harvest-apple.webp `
- `frontend/public/images/reward/harvest-cherry.webp `
- `frontend/public/images/reward/harvest-orange.webp `
- `frontend/public/images/reward/harvest-peach.webp `
- `frontend/public/images/reward/harvest-pear.webp `
- `frontend/public/images/reward/resource-brick.webp `
- `frontend/public/images/reward/resource-clay.webp `
- `frontend/public/images/reward/resource-cloth.webp `
- `frontend/public/images/reward/resource-floor.webp `
- `frontend/public/images/reward/resource-iron.webp `
- `frontend/public/images/reward/resource-wallpaper.webp `
- `frontend/public/images/reward/resource-wood.webp `
- `frontend/public/images/room/char-apple-idle.webp `
- `frontend/public/images/room/char-bboyami-idle.png `
- `frontend/public/images/room/char-bboyami-idle.webp `
- `frontend/public/images/room/char-bingti-idle.webp `
- `frontend/public/images/room/char-cida-idle.png `
- `frontend/public/images/room/char-cida-idle.webp `
- `frontend/public/images/room/char-maple-idle.webp `
- `frontend/public/images/room/char-michel-idle.webp `
- `frontend/public/images/room/char-richard-idle.png `
- `frontend/public/images/room/char-richard-idle.webp `
- `frontend/public/images/room/char-zzuni-idle.webp `
- `frontend/src/components/common/InstructionText.jsx `
- `frontend/src/components/common/Subtitle.jsx `
- `frontend/src/components/common/useSpaceKey.js `
- `frontend/src/constants/characters.js `
- `frontend/src/constants/gatherReward.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/constants/items.js `
- `frontend/src/index.css `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/MyCharacterPanel.jsx `
- `frontend/src/pages/game/RewardDrop.jsx `
- `frontend/src/pages/game/TurnCharacterPanel.jsx `
- `frontend/src/pages/game/TurnCounter.jsx `
- `frontend/src/pages/game/rewardTile/GatherDiscoverScreen.jsx `
- `frontend/src/pages/game/rewardTile/GatherGetScreen.jsx `
- `frontend/src/pages/game/rewardTile/GatherTile.css `
- `frontend/src/pages/game/rewardTile/GatherTile.jsx `

</details>

### [#148](https://github.com/three-dev-team/build-my-home/pull/148) · feat(item): 아이템칸 UI 전면 개편 및 보상 플로우 통합

- 분류: 아이템 · UI/획득 흐름
- 상태: 병합 2026-02-02 · 작성자: `hyebin-dev`
- 확인한 변경: ItemTile의 발견·획득·선택·완료 화면 개편, 서버 enum/키를 연결하는 아이템 키 정규화, Gather 화면 재사용 및 이미지 리소스.
- 변경 파일: diff 기준 51개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/148/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/inventory/APPLE.webp `
- `frontend/public/images/inventory/BRICK.webp `
- `frontend/public/images/inventory/CHERRY.webp `
- `frontend/public/images/inventory/CLAY.webp `
- `frontend/public/images/inventory/CLOTH.webp `
- `frontend/public/images/inventory/CUSTOM_DICE.webp `
- `frontend/public/images/inventory/DOUBLE_DICE.webp `
- `frontend/public/images/inventory/FISH_LARGE.webp `
- `frontend/public/images/inventory/FISH_MEDIUM.webp `
- `frontend/public/images/inventory/FISH_SMALL.webp `
- `frontend/public/images/inventory/FLOORING.webp `
- `frontend/public/images/inventory/GOLD_DICE.webp `
- `frontend/public/images/inventory/GOLD_MIRROR.webp `
- `frontend/public/images/inventory/GOLD_PIPE.webp `
- `frontend/public/images/inventory/IRON.webp `
- `frontend/public/images/inventory/MIRROR.webp `
- `frontend/public/images/inventory/ORANGE.webp `
- `frontend/public/images/inventory/PEACH.webp `
- `frontend/public/images/inventory/PEAR.webp `
- `frontend/public/images/inventory/PIPE.webp `
- `frontend/public/images/inventory/WALLPAPER.webp `
- `frontend/public/images/inventory/WOOD.webp `
- `frontend/public/images/inventory/icon-LLfish.webp `
- `frontend/public/images/inventory/icon-Lfish.webp `
- `frontend/public/images/inventory/icon-Mfish1.webp `
- `frontend/public/images/inventory/icon-Mfish2.webp `
- `frontend/public/images/inventory/icon-Sfish1.webp `
- `frontend/public/images/inventory/icon-Sfish2.webp `
- `frontend/public/images/inventory/icon-apple.webp `
- `frontend/public/images/inventory/icon-brick.webp `
- `frontend/public/images/inventory/icon-cherry.webp `
- `frontend/public/images/inventory/icon-clay.webp `
- `frontend/public/images/inventory/icon-cloth.webp `
- `frontend/public/images/inventory/icon-floor.webp `
- `frontend/public/images/inventory/icon-iron.webp `
- `frontend/public/images/inventory/icon-orange.webp `
- `frontend/public/images/inventory/icon-peach.webp `
- `frontend/public/images/inventory/icon-pear.webp `
- `frontend/public/images/inventory/icon-wallpaper.webp `
- `frontend/public/images/inventory/icon-wood.webp `
- `frontend/public/images/inventory/inventory.webp `
- `frontend/public/images/inventory/ui-inventory.svg `
- `frontend/src/constants/items.js `
- `frontend/src/pages/game/ItemTile/CompleteScreen.jsx `
- `frontend/src/pages/game/ItemTile/DiscoverScreen.jsx `
- `frontend/src/pages/game/ItemTile/GetScreen.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.css `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/ItemTile/SelectScreen.jsx `
- `frontend/src/pages/game/rewardTile/GatherDiscoverScreen.jsx `
- `frontend/src/pages/game/rewardTile/GatherGetScreen.jsx `

</details>

### [#149](https://github.com/three-dev-team/build-my-home/pull/149) · fix(reward): reward 에러 수정

- 분류: 보상 · 예외/메타
- 상태: 병합 2026-02-02 · 작성자: `hyebin-dev`
- 확인한 변경: ItemType 및 gatherReward/houseLevel/items 상수 수정, 획득 화면 mainLine 문구와 아이템 관련 오류 보완.
- 변경 파일: diff 기준 10개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/149/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/dto/ItemType.java `
- `frontend/public/images/item/item-fishing_chance.webp `
- `frontend/public/images/item/item-kk_ticket.webp `
- `frontend/public/images/item/item-tarantula.webp `
- `frontend/public/images/item/item-watering.webp `
- `frontend/src/constants/gatherReward.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/constants/items.js `
- `frontend/src/pages/game/rewardTile/GatherDiscoverScreen.jsx `
- `frontend/src/pages/game/rewardTile/GatherGetScreen.jsx `

</details>

### [#153](https://github.com/three-dev-team/build-my-home/pull/153) · fix(reward): reward css 변경

- 분류: 보상 · 서버/UI 통합
- 상태: 병합 2026-02-02 · 작성자: `hyebin-dev`
- 확인한 변경: RewardService.prepareReward에서 지급 요약 및 uiStep/actionDataStr 준비, REWARD_CONFIRM/REWARD_NEXT 등 서버 액션과 보상 화면 연결. GatherFlowService 제거 흐름 및 보상·아이템·집·패널 CSS/메타 수정.
- 변경 파일: diff 기준 71개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/153/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/HarvestType.java `
- `backend/src/main/java/com/buildmyhome/reward/service/GatherFlowService.java `
- `backend/src/main/java/com/buildmyhome/reward/service/RewardService.java `
- `frontend/public/images/inventory/icon-fish-large.webp `
- `frontend/public/images/inventory/icon-fish-medium-1.webp `
- `frontend/public/images/inventory/icon-fish-medium-2.webp `
- `frontend/public/images/inventory/icon-fish-rare.webp `
- `frontend/public/images/inventory/icon-fish-small-1.webp `
- `frontend/public/images/inventory/icon-fish-small-2.webp `
- `frontend/public/images/inventory/ui-inventory.svg `
- `frontend/public/images/room/icon-apple-active.webp `
- `frontend/public/images/room/icon-apple-idle.webp `
- `frontend/public/images/room/icon-bboyami-active.webp `
- `frontend/public/images/room/icon-bboyami-idle.webp `
- `frontend/public/images/room/icon-bingti-active.webp `
- `frontend/public/images/room/icon-bingti-idle.webp `
- `frontend/public/images/room/icon-cida-active.webp `
- `frontend/public/images/room/icon-cida-idle.webp `
- `frontend/public/images/room/icon-maple-active.webp `
- `frontend/public/images/room/icon-maple-idle.webp `
- `frontend/public/images/room/icon-michel-active.webp `
- `frontend/public/images/room/icon-michel-idle.webp `
- `frontend/public/images/room/icon-richard-active.webp `
- `frontend/public/images/room/icon-richard-idle.webp `
- `frontend/public/images/room/icon-zzuni-active.webp `
- `frontend/public/images/room/icon-zzuni-idle.webp `
- `frontend/public/images/roomlist/icon-apple.png `
- `frontend/public/images/roomlist/icon-apple.webp `
- `frontend/public/images/roomlist/icon-bboyami.png `
- `frontend/public/images/roomlist/icon-bboyami.webp `
- `frontend/public/images/roomlist/icon-bingti.png `
- `frontend/public/images/roomlist/icon-bingti.webp `
- `frontend/public/images/roomlist/icon-cida.png `
- `frontend/public/images/roomlist/icon-cida.webp `
- `frontend/public/images/roomlist/icon-dice-10.png `
- `frontend/public/images/roomlist/icon-dice-10.webp `
- `frontend/public/images/roomlist/icon-dice-20.png `
- `frontend/public/images/roomlist/icon-dice-20.webp `
- `frontend/public/images/roomlist/icon-dice-30.png `
- `frontend/public/images/roomlist/icon-dice-30.webp `
- `frontend/public/images/roomlist/icon-dice-40.png `
- `frontend/public/images/roomlist/icon-dice-40.webp `
- `frontend/public/images/roomlist/icon-leaf.webp `
- `frontend/public/images/roomlist/icon-maple.png `
- `frontend/public/images/roomlist/icon-maple.webp `
- `frontend/public/images/roomlist/icon-michel.png `
- `frontend/public/images/roomlist/icon-michel.webp `
- `frontend/public/images/roomlist/icon-richard.png `
- `frontend/public/images/roomlist/icon-richard.webp `
- `frontend/public/images/roomlist/icon-zzuni.png `
- `frontend/public/images/roomlist/icon-zzuni.webp `
- `frontend/src/constants/gatherReward.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/constants/reward.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/House.jsx `
- `frontend/src/pages/game/Inventory.jsx `
- `frontend/src/pages/game/ItemTile/GetScreen.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.css `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/MyCharacterPanel.jsx `
- `frontend/src/pages/game/PlayerStatusPanel.jsx `
- `frontend/src/pages/game/TurnCounter.jsx `
- `frontend/src/pages/game/css/GamePage.css `
- `frontend/src/pages/game/css/PlayerActionPanel.css `
- `frontend/src/pages/game/css/PlayerStatusPanel.css `
- `frontend/src/pages/game/rewardTile/RewardDiscoverScreen.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `
- `frontend/src/pages/game/rewardTile/RewardTile.css `
- `frontend/src/pages/game/rewardTile/RewardTile.jsx `

</details>

### [#154](https://github.com/three-dev-team/build-my-home/pull/154) · design(item): item칸 화면 작업

- 분류: 아이템 · 반응형/UI
- 상태: 병합 2026-02-03 · 작성자: `hyebin-dev`
- 확인한 변경: ItemTile과 발견·선택·완료 화면 cqw/cqh 기반 디자인, 캐릭터/색상 상수, 선택 상태와 턴별 조작 UI 보완.
- 변경 파일: diff 기준 15개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/154/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/board/bg-buildhouse-main.jpg `
- `frontend/public/images/board/bg-buildhouse-naugul.jpg `
- `frontend/public/images/board/ui-buildhouse.webp `
- `frontend/public/images/character/char-apple-back.webp `
- `frontend/public/images/character/char-bingti-back.webp `
- `frontend/public/images/character/char-maple-back.webp `
- `frontend/public/images/character/char-michel-back.webp `
- `frontend/src/components/common/InstructionText.css `
- `frontend/src/constants/characters.js `
- `frontend/src/constants/colors.js `
- `frontend/src/pages/game/ItemTile/CompleteScreen.jsx `
- `frontend/src/pages/game/ItemTile/DiscoverScreen.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.css `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/ItemTile/SelectScreen.jsx `

</details>

### [#156](https://github.com/three-dev-team/build-my-home/pull/156) · fix(board): 오류 수정

- 분류: 보드 · 집/무 판매
- 상태: 병합 2026-02-03 · 작성자: `hyebin-dev`
- 확인한 변경: ExitButton 공통 컴포넌트와 위치, houseLevel 아이콘 정규화, 집 화면과 RadishSell 분리, PlayerActionPanel·PlayerStatusPanel·캐릭터 이미지 연동.
- 변경 파일: diff 기준 21개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/156/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/board/bg-buildhouse-main.jpg `
- `frontend/public/images/board/bg-buildhouse-main.webp `
- `frontend/public/images/board/bg-buildhouse-naugul.jpg `
- `frontend/public/images/board/bg-buildhouse-naugul.webp `
- `frontend/public/images/board/icon-click.svg `
- `frontend/public/images/board/icon-house.webp `
- `frontend/public/images/character/char-apple-seat-backward.webp `
- `frontend/public/images/character/char-bingti-seat-backward.webp `
- `frontend/public/images/character/char-maple-seat-backward.webp `
- `frontend/public/images/character/char-michel-seat-backward.webp `
- `frontend/src/components/common/ExitButton.jsx `
- `frontend/src/constants/characters.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/House.jsx `
- `frontend/src/pages/game/Inventory.jsx `
- `frontend/src/pages/game/PlayerActionPanel.jsx `
- `frontend/src/pages/game/PlayerStatusPanel.jsx `
- `frontend/src/pages/game/RadishSell.jsx `
- `frontend/src/pages/game/TurnCounter.jsx `
- `frontend/src/pages/game/house/House.jsx `

</details>

### [#157](https://github.com/three-dev-team/build-my-home/pull/157) · design(house): 마을회관 페이지

- 분류: 마을회관 · 화면
- 상태: 병합 2026-02-03 · 작성자: `hyebin-dev`
- 확인한 변경: HouseStep0·HouseStep1Naugul 화면과 CSS, Subtitle 색상 fallback 및 타이핑/표현 개선. 마을회관 선택 화면 구성.
- 변경 파일: diff 기준 7개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/157/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/common/icon-spacebar.svg `
- `frontend/src/components/common/Subtitle.css `
- `frontend/src/components/common/Subtitle.jsx `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseStep0.jsx `
- `frontend/src/pages/game/house/HouseStep1Naugul.css `
- `frontend/src/pages/game/house/HouseStep1Naugul.jsx `

</details>

### [#161](https://github.com/three-dev-team/build-my-home/pull/161) · feat(panel) : house 안에서도 열리도록 수정

- 분류: 집 · ATM/인벤토리 상태
- 상태: 병합 2026-02-03 · 작성자: `hyebin-dev`
- 확인한 변경: GameState의 플레이어별 UI 복귀 상태 Map 및 WAITING_ATM/INVENTORY/무 판매 상태 흐름, GameWsController·MupaniServiceImpl·RewardService 변경. 집 안에서 ATM/인벤토리 사용과 재료/보상/자막 화면 보완.
- 변경 파일: diff 기준 27개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/161/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameState.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `backend/src/main/java/com/buildmyhome/mupani/service/MupaniServiceImpl.java `
- `backend/src/main/java/com/buildmyhome/reward/service/RewardService.java `
- `frontend/public/images/board/bg-atm-calculator.jpg `
- `frontend/public/images/board/bg-atm-loading.jpg `
- `frontend/public/images/board/bg-atm.jpg `
- `frontend/public/images/character/char-apple-atm.webp `
- `frontend/public/images/character/char-bingti-atm.webp `
- `frontend/public/images/character/char-maple-atm.webp `
- `frontend/public/images/character/char-michel-atm.webp `
- `frontend/src/components/common/Subtitle.css `
- `frontend/src/components/common/Subtitle.jsx `
- `frontend/src/constants/characters.js `
- `frontend/src/constants/colors.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/PlayerActionPanel.jsx `
- `frontend/src/pages/game/RadishSell.jsx `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseCommon.css `
- `frontend/src/pages/game/house/HouseStep0.jsx `
- `frontend/src/pages/game/house/HouseStep1Naugul.jsx `
- `frontend/src/pages/game/house/HouseStep2Materials.css `
- `frontend/src/pages/game/house/HouseStep2Materials.jsx `
- `frontend/src/pages/game/rewardTile/RewardTile.jsx `

</details>

### [#166](https://github.com/three-dev-team/build-my-home/pull/166) · design(house) : 마을회관 디자인 및 오류 해결

- 분류: 마을회관 · 순위/아이템
- 상태: 병합 2026-02-03 · 작성자: `hyebin-dev`
- 확인한 변경: PlayerStatusPanel 순위 표현, TurnCharacterPanel 현재 턴 순서, 집 재료·업그레이드 화면 및 이동/복귀, 아이템칸 3개 오류 및 보상 화면 수정.
- 변경 파일: diff 기준 17개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/166/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/common/icon-arrow-right.svg `
- `frontend/public/images/common/icon-lock.svg `
- `frontend/src/constants/colors.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/MyCharacterPanel.jsx `
- `frontend/src/pages/game/PlayerStatusPanel.jsx `
- `frontend/src/pages/game/TurnCharacterPanel.jsx `
- `frontend/src/pages/game/css/GamePage.css `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseStep0.jsx `
- `frontend/src/pages/game/house/HouseStep1Naugul.jsx `
- `frontend/src/pages/game/house/HouseStep2Materials.jsx `
- `frontend/src/pages/game/house/HouseStep3Upgrade.css `
- `frontend/src/pages/game/house/HouseStep3Upgrade.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `

</details>

### [#170](https://github.com/three-dev-team/build-my-home/pull/170) · fix(front): 하드코딩 요소 제거 및 house 페이지

- 분류: 집 · 상태/상수 정리
- 상태: 병합 2026-02-04 · 작성자: `hyebin-dev`
- 확인한 변경: 백엔드 HouseLevel·GameState·GameStatus/WS 처리와 프런트 houseLevel 메타 통일, ATM/인벤토리 상태 전환·닫기 처리 정리, 하드코딩 축소. 집 업그레이드/완료·무 판매·보상·아이템·패널 화면 변경.
- 변경 파일: diff 기준 43개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/170/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameState.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `backend/src/main/java/com/buildmyhome/house/constants/HouseLevel.java `
- `frontend/public/images/board/bg-mupanisell.webp `
- `frontend/public/images/board/ui-mupani-sell.webp `
- `frontend/public/images/board/ui-radish.webp `
- `frontend/public/images/common/ui-bubble-service.svg `
- `frontend/src/components/common/AutoMove.jsx `
- `frontend/src/components/common/InstructionText.css `
- `frontend/src/constants/colors.js `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/constants/items.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Inventory.jsx `
- `frontend/src/pages/game/ItemTile/CompleteScreen.jsx `
- `frontend/src/pages/game/ItemTile/DiscoverScreen.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.css `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/ItemTile/SelectScreen.jsx `
- `frontend/src/pages/game/Loan.jsx `
- `frontend/src/pages/game/PlayerActionPanel.jsx `
- `frontend/src/pages/game/PlayerStatusPanel.jsx `
- `frontend/src/pages/game/RadishSell.jsx `
- `frontend/src/pages/game/TurnCharacterPanel.jsx `
- `frontend/src/pages/game/TurnCounter.jsx `
- `frontend/src/pages/game/css/PlayerActionPanel.css `
- `frontend/src/pages/game/css/PlayerStatusPanel.css `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseStep1Naugul.css `
- `frontend/src/pages/game/house/HouseStep2Materials.css `
- `frontend/src/pages/game/house/HouseStep3Upgrade.css `
- `frontend/src/pages/game/house/HouseStep3Upgrade.jsx `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.css `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.jsx `
- `frontend/src/pages/game/radish/RadishSell.jsx `
- `frontend/src/pages/game/radish/RadishSellComplete.jsx `
- `frontend/src/pages/game/radish/RadishSellInput.css `
- `frontend/src/pages/game/radish/RadishSellInput.jsx `
- `frontend/src/pages/game/rewardTile/RewardDiscoverScreen.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `
- `frontend/src/pages/game/rewardTile/RewardTile.css `
- `frontend/src/pages/game/rewardTile/RewardTile.jsx `

</details>

### [#174](https://github.com/three-dev-team/build-my-home/pull/174) · fix(house): 하드코딩 요소 제거 및 character 수정

- 분류: 집 · 하드코딩 제거
- 상태: 병합 2026-02-04 · 작성자: `hyebin-dev`
- 확인한 변경: 집 단계별 UI에서 캐릭터 및 플레이어 정보와 공통 레벨 메타 사용, 재료·업그레이드·완료 화면과 이미지 경로 변경.
- 변경 파일: diff 기준 19개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/174/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/board/bg-atm.jpg `
- `frontend/public/images/board/bg-atm.webp `
- `frontend/public/images/character/char-apple-right.webp `
- `frontend/public/images/character/char-bingti-right.webp `
- `frontend/public/images/character/char-maple-right.webp `
- `frontend/public/images/character/char-michel-right.webp `
- `frontend/src/constants/characters.js `
- `frontend/src/constants/colors.js `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseCommon.css `
- `frontend/src/pages/game/house/HouseStep0.jsx `
- `frontend/src/pages/game/house/HouseStep1Naugul.css `
- `frontend/src/pages/game/house/HouseStep1Naugul.jsx `
- `frontend/src/pages/game/house/HouseStep2Materials.css `
- `frontend/src/pages/game/house/HouseStep2Materials.jsx `
- `frontend/src/pages/game/house/HouseStep3Upgrade.css `
- `frontend/src/pages/game/house/HouseStep3Upgrade.jsx `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.css `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.jsx `

</details>

### [#187](https://github.com/three-dev-team/build-my-home/pull/187) · design(radish): 무 판매 페이지 및 인벤토리 수정

- 분류: 무 판매 · 인벤토리/ATM UI
- 상태: 병합 2026-02-05 · 작성자: `hyebin-dev`
- 확인한 변경: 무 판매 입력·완료 화면, 인벤토리 무 수량 표시, Loan/Inventory 관전자 화면, 공통 DialogBox·NumberPad 및 ATM 계산기 UI 개선.
- 변경 파일: diff 기준 20개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/187/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/public/images/common/icon-backspace.svg `
- `frontend/public/images/mupani/EndRadish.webp `
- `frontend/public/images/mupani/radish.webp `
- `frontend/src/components/common/AutoMove.jsx `
- `frontend/src/components/common/DialogBox.css `
- `frontend/src/components/common/DialogBox.jsx `
- `frontend/src/components/common/NumberPad.css `
- `frontend/src/components/common/NumberPad.jsx `
- `frontend/src/constants/colors.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Inventory.jsx `
- `frontend/src/pages/game/Loan.jsx `
- `frontend/src/pages/game/atm/AtmCalculator.css `
- `frontend/src/pages/game/atm/AtmCalculator.jsx `
- `frontend/src/pages/game/atm/Loan.jsx `
- `frontend/src/pages/game/css/GamePage.css `
- `frontend/src/pages/game/radish/RadishSell.jsx `
- `frontend/src/pages/game/radish/RadishSellComplete.jsx `
- `frontend/src/pages/game/radish/RadishSellInput.css `
- `frontend/src/pages/game/radish/RadishSellInput.jsx `

</details>

### [#190](https://github.com/three-dev-team/build-my-home/pull/190) · fix(mupani): 무파니칸 디자인/백 로직 변경

- 분류: 무파니 · 종료 예약/집 동기화
- 상태: 병합 2026-02-05 · 작성자: `hyebin-dev`
- 확인한 변경: 전원 결정 뒤 10초 예약 종료 정책, 방별 ScheduledFuture 추적 및 취소 처리, refreshHouseInfos로 집 등급 동기화, 무파니·ATM·판매 UI 변경. 후속 #211에서 지연 정책 재조정.
- 변경 파일: diff 기준 19개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/190/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GamePlayerState.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `backend/src/main/java/com/buildmyhome/mupani/service/MupaniServiceImpl.java `
- `frontend/public/images/board/bg-atm-calculator.jpg `
- `frontend/public/images/board/bg-atm-calculator.webp `
- `frontend/public/images/board/bg-atm-loading.jpg `
- `frontend/public/images/board/bg-atm-loading.webp `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Mupani.jsx `
- `frontend/src/pages/game/atm/AtmCalculator.css `
- `frontend/src/pages/game/atm/AtmCalculator.jsx `
- `frontend/src/pages/game/atm/Loan.jsx `
- `frontend/src/pages/game/css/GamePage.css `
- `frontend/src/pages/game/css/Mupani.css `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.jsx `
- `frontend/src/pages/game/radish/RadishSell.jsx `
- `frontend/src/pages/game/radish/RadishSellComplete.jsx `

</details>

### [#197](https://github.com/three-dev-team/build-my-home/pull/197) · fix(design): 세부사항 디자인 및 오류 개선

- 분류: 낚시 · 떡밥/대출/관전
- 상태: 병합 2026-02-06 · 작성자: `hyebin-dev`
- 확인한 변경: 낚시 시작 요청 useBait 및 보유 떡밥 1개 소모 조건, 이전 세션/대기 타이머 정리, 낚시 enum·단계와 화면 분리. 대출 상한 9999 및 수수료 고려 흐름, 대출 중복 자막·무 판매 관전자·하이라이트 자막 수정.
- 변경 파일: diff 기준 65개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/197/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/fishing/dto/StartFishingRequest.java `
- `backend/src/main/java/com/buildmyhome/fishing/handler/FishingHandler.java `
- `backend/src/main/java/com/buildmyhome/fishing/policy/FishingPolicy.java `
- `backend/src/main/java/com/buildmyhome/fishing/service/FishingService.java `
- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GamePlayerState.java `
- `backend/src/main/java/com/buildmyhome/game/dto/GameStatus.java `
- `backend/src/main/java/com/buildmyhome/game/dto/HarvestType.java `
- `backend/src/main/java/com/buildmyhome/loan/service/LoanServiceImpl.java `
- `frontend/public/images/bg-fishing.webp `
- `frontend/public/images/character/char-apple-fail.webp `
- `frontend/public/images/character/char-apple-fishing.webp `
- `frontend/public/images/character/char-apple-success.webp `
- `frontend/public/images/character/char-bingti-fail.webp `
- `frontend/public/images/character/char-bingti-fishing.webp `
- `frontend/public/images/character/char-bingti-success.webp `
- `frontend/public/images/character/char-maple-fail.webp `
- `frontend/public/images/character/char-maple-fishing.webp `
- `frontend/public/images/character/char-maple-success.webp `
- `frontend/public/images/character/char-michel-fail.webp `
- `frontend/public/images/character/char-michel-fishing.webp `
- `frontend/public/images/character/char-michel-success.webp `
- `frontend/public/images/fishing/Lfish_panel.webp `
- `frontend/public/images/fishing/Lfish_success.webp `
- `frontend/public/images/fishing/Lfish_tension_icon.webp `
- `frontend/public/images/fishing/S_Mfish_panel.webp `
- `frontend/public/images/fishing/bar_frame.webp `
- `frontend/public/images/fishing/bg.webp `
- `frontend/public/images/fishing/bobber.webp `
- `frontend/public/images/fishing/character.webp `
- `frontend/public/images/fishing/fail_fishing.webp `
- `frontend/public/images/fishing/fish.webp `
- `frontend/public/images/fishing/fish_shadow.png `
- `frontend/public/images/fishing/fishing_bg.webp `
- `frontend/public/images/fishing/gauge_base.webp `
- `frontend/public/images/fishing/gauge_success.webp `
- `frontend/public/images/fishing/justin_intro.webp `
- `frontend/public/images/fishing/justin_start.webp `
- `frontend/public/images/fishing/progress.webp `
- `frontend/public/images/fishing/ripple.webp `
- `frontend/public/images/fishing/splash.webp `
- `frontend/public/images/fishing/success_fishing.webp `
- `frontend/public/images/mupani/bg-mupanitile.jpg `
- `frontend/public/images/mupani/bg-mupanitile.webp `
- `frontend/src/components/common/DialogBox.jsx `
- `frontend/src/constants/characters.js `
- `frontend/src/constants/gameConstants.js `
- `frontend/src/constants/reward.js `
- `frontend/src/pages/game/Fishing.jsx `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Mupani.jsx `
- `frontend/src/pages/game/PlayerActionPanel.jsx `
- `frontend/src/pages/game/atm/AtmCalculator.css `
- `frontend/src/pages/game/atm/AtmCalculator.jsx `
- `frontend/src/pages/game/atm/Loan.jsx `
- `frontend/src/pages/game/atm/LoanView.jsx `
- `frontend/src/pages/game/css/Fishing.css `
- `frontend/src/pages/game/css/Mupani.css `
- `frontend/src/pages/game/fishing/Fishing.css `
- `frontend/src/pages/game/fishing/Fishing.jsx `
- `frontend/src/pages/game/fishing/FishingInGame.jsx `
- `frontend/src/pages/game/fishing/FishingIntro.jsx `
- `frontend/src/pages/game/fishing/FishingResult.jsx `
- `frontend/src/pages/game/fishing/useFishingEventState.jsx `
- `frontend/src/pages/game/radish/RadishSell.jsx `

</details>

### [#198](https://github.com/three-dev-team/build-my-home/pull/198) · fix

- 분류: 서버 · 구문 보완
- 상태: 병합 2026-02-06 · 작성자: `hyebin-dev`
- 확인한 변경: GameWsController에서 닫는 중괄호 1줄을 추가한 소규모 구문 수정. 별도 기능으로 과장하지 않음.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/198/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `

</details>

### [#208](https://github.com/three-dev-team/build-my-home/pull/208) · fix(BMH-272): 캐릭터 사라짐 현상 해결 및 연타 방지 서버 로직 구성

- 분류: 서버 · 연타 방지/아이템
- 상태: 병합 2026-02-07 · 작성자: `hyebin-dev`
- 확인한 변경: GameWsController의 room/member별 최근 eventKey+actionType 중복 확인, 일부 액션 반복 입력 차단. 아이템칸 캐릭터/배경, dialog 비율, 최고 집 이미지, 다음 레벨 재료 판별 및 대출 상환 안내 보완. 원자적 분산 멱등성 보장으로 해석하지 않음.
- 변경 파일: diff 기준 10개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/208/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `frontend/src/components/common/DialogBox.css `
- `frontend/src/constants/houseLevel.js `
- `frontend/src/pages/game/ItemTile/DiscoverScreen.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/ItemTile/SelectScreen.jsx `
- `frontend/src/pages/game/PlayerStatusPanel.jsx `
- `frontend/src/pages/game/atm/Loan.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `
- `frontend/src/pages/game/rewardTile/RewardTile.jsx `

</details>

### [#211](https://github.com/three-dev-team/build-my-home/pull/211) · fix(BMH-272): 아이템칸 캐릭터 사라짐 보충 해결 및 오류 해결

- 분류: 안정화 · 무파니/집/아이템
- 상태: 병합 2026-02-08 · 작성자: `hyebin-dev`
- 확인한 변경: HOUSE_FINISH_OK 상태/닫기/최종 흐름, 집 부족 재료 계산, 무 판매의 현재 플레이어 및 관전자 제어, 아이템 후보 중복 요청/확인 잠금. 전원 결정 종료 지연 상수를 10초→7초로 조정 및 예약 조건 개선.
- 변경 파일: diff 기준 15개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/211/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `backend/src/main/java/com/buildmyhome/mupani/service/MupaniServiceImpl.java `
- `frontend/src/pages/game/ItemTile/DiscoverScreen.jsx `
- `frontend/src/pages/game/ItemTile/ItemTile.css `
- `frontend/src/pages/game/ItemTile/ItemTile.jsx `
- `frontend/src/pages/game/ItemTile/SelectScreen.jsx `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseCommon.css `
- `frontend/src/pages/game/house/HouseStep2Materials.css `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.css `
- `frontend/src/pages/game/house/HouseStep4BuildFinish.jsx `
- `frontend/src/pages/game/radish/RadishSell.jsx `
- `frontend/src/pages/game/radish/RadishSellComplete.jsx `
- `frontend/src/pages/game/radish/RadishSellInput.css `
- `frontend/src/pages/game/radish/RadishSellInput.jsx `

</details>

### [#212](https://github.com/three-dev-team/build-my-home/pull/212) · feat(front): 한글 조사 자동 선택 유틸 추가

- 분류: 공통 UI · 한글 조사
- 상태: 병합 2026-02-08 · 작성자: `hyebin-dev`
- 확인한 변경: 한글 음절 종성 판단 및 조사 선택 공통 유틸, 카드·무파니·주사위·스탬프·대출·집·보상 문구 적용.
- 변경 파일: diff 기준 12개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/212/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/constants/houseLevel.js `
- `frontend/src/constants/josa.js `
- `frontend/src/constants/reward.js `
- `frontend/src/pages/game/Machurilla/CardSelectScreen.jsx `
- `frontend/src/pages/game/Mupani.jsx `
- `frontend/src/pages/game/RollDicePage.jsx `
- `frontend/src/pages/game/Stamp.jsx `
- `frontend/src/pages/game/atm/Loan.jsx `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseStep3Upgrade.jsx `
- `frontend/src/pages/game/itemEffect/CustomDice.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `

</details>

### [#214](https://github.com/three-dev-team/build-my-home/pull/214) · refactor(front): josa 유틸 위치 이동 및 import 경로 정리

- 분류: 공통 UI · 리팩터링
- 상태: 병합 2026-02-08 · 작성자: `hyebin-dev`
- 확인한 변경: josa 유틸 constants에서 utils로 이동, 관련 import 수정과 대출 문구 정리.
- 변경 파일: diff 기준 10개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/214/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/pages/game/Machurilla/CardSelectScreen.jsx `
- `frontend/src/pages/game/Mupani.jsx `
- `frontend/src/pages/game/RollDicePage.jsx `
- `frontend/src/pages/game/Stamp.jsx `
- `frontend/src/pages/game/atm/Loan.jsx `
- `frontend/src/pages/game/house/House.jsx `
- `frontend/src/pages/game/house/HouseStep3Upgrade.jsx `
- `frontend/src/pages/game/itemEffect/CustomDice.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `
- `frontend/src/utils/josa.js `

</details>

### [#215](https://github.com/three-dev-team/build-my-home/pull/215) · feat(front): 닉네임 조사 처리 적용

- 분류: 공통 UI · 닉네임 확장
- 상태: 병합 2026-02-08 · 작성자: `hyebin-dev`
- 확인한 변경: 한글 외 숫자·영문자 마지막 글자에 따른 조사 선택 규칙 확장, 집 완료·더블/골드 주사위 문구 적용.
- 변경 파일: diff 기준 4개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/215/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `frontend/src/pages/game/house/HouseStep4BuildFinish.jsx `
- `frontend/src/pages/game/itemEffect/DoubleDice.jsx `
- `frontend/src/pages/game/itemEffect/GoldDice.jsx `
- `frontend/src/utils/josa.js `

</details>

### [#221](https://github.com/three-dev-team/build-my-home/pull/221) · feat(BMH-34): 낚시칸 디자인 및 인벤토리 상점 아이템 추가

- 분류: 낚시 · 단계/난이도/상점
- 상태: 병합 2026-02-08 · 작성자: `hyebin-dev`
- 확인한 변경: LARGE 펌프 장력 값 조절, 대기 시작 타임아웃 및 FISHING_INTRO_NEXT·떡밥 결정 단계, 현재 턴 플레이어 상점 아이템 기반 떡밥 보유 확인, 인벤토리 상점 아이템 표시와 낚시 컴포넌트/스타일 개선.
- 변경 파일: diff 기준 13개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/221/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/fishing/policy/FishingPolicy.java `
- `backend/src/main/java/com/buildmyhome/fishing/service/FishingService.java `
- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `
- `frontend/src/constants/characters.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/Inventory.jsx `
- `frontend/src/pages/game/fishing/Fishing.css `
- `frontend/src/pages/game/fishing/Fishing.jsx `
- `frontend/src/pages/game/fishing/FishingEventState.jsx `
- `frontend/src/pages/game/fishing/FishingInGame.jsx `
- `frontend/src/pages/game/fishing/FishingIntro.jsx `
- `frontend/src/pages/game/fishing/FishingResult.jsx `
- `frontend/src/pages/game/fishing/useFishingEventState.jsx `

</details>

### [#224](https://github.com/three-dev-team/build-my-home/pull/224) · fix(merge): 충돌 오류 해결

- 분류: 협업 · 병합 충돌
- 상태: 병합 2026-02-09 · 작성자: `hyebin-dev`
- 확인한 변경: GameWsController의 대출·스탬프·상점·KK·Swap 등 여러 액션 switch 흐름 충돌 정리. 충돌 해소 과정에 포함된 기존 팀 기능을 본인 신규 기능으로 집계하지 않음.
- 변경 파일: diff 기준 1개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/224/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/controller/GameWsController.java `

</details>

### [#228](https://github.com/three-dev-team/build-my-home/pull/228) · design(board): 보드판 좌표 계산 및 플레이어 마커 위치 조정

- 분류: 보드 · 좌표/마커
- 상태: 병합 2026-02-09 · 작성자: `hyebin-dev`
- 확인한 변경: BoardData 및 GameConstants의 보드 크기 24→28 변경, 좌표 계산과 마커 위치/그림자, GamePage 색상 상수화, 이탈/스킵 문구 조사 적용.
- 변경 파일: diff 기준 12개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/228/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/constants/BoardData.java `
- `backend/src/main/java/com/buildmyhome/game/constants/GameConstants.java `
- `frontend/public/images/bg-board.webp `
- `frontend/src/constants/boardData.js `
- `frontend/src/pages/game/GamePage.jsx `
- `frontend/src/pages/game/MainBoardPage.jsx `
- `frontend/src/pages/game/PlayerLeft.jsx `
- `frontend/src/pages/game/PlayerMarker.jsx `
- `frontend/src/pages/game/PlayerSkipped.jsx `
- `frontend/src/pages/game/css/GamePage.css `
- `frontend/src/pages/game/css/MainBoardPage.css `
- `frontend/src/pages/game/css/PlayerMarker.css `

</details>

### [#232](https://github.com/three-dev-team/build-my-home/pull/232) · fix(front): 오류 개선

- 분류: 보드 · KK/보상 UI
- 상태: 병합 2026-02-09 · 작성자: `hyebin-dev`
- 확인한 변경: KK_SONG_COUNT 2→4 및 음악 데이터·선택 UI, 보드 이동 애니메이션 보완, 재화 보상 화면에서 현재 턴 플레이어 기준 집 레벨/필요 재료 확인.
- 변경 파일: diff 기준 6개 (소스/설정 및 리소스 포함). [실제 변경 코드 보기](https://github.com/three-dev-team/build-my-home/pull/232/files)

<details>
<summary>변경 파일 전체 목록 (diff 기준)</summary>

- `backend/src/main/java/com/buildmyhome/game/constants/GameConstants.java `
- `frontend/src/constants/kkData.js `
- `frontend/src/pages/game/KK.jsx `
- `frontend/src/pages/game/MainBoardPage.jsx `
- `frontend/src/pages/game/rewardTile/RewardGetScreen.jsx `
- `frontend/src/pages/game/rewardTile/RewardTile.jsx `

</details>
