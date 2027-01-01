# 진상규명 — 개인 기여 기록

[팀 원본 저장소](https://github.com/Silbet/Jinsang-gyumyeong) · [GitHub PR 목록](https://github.com/Silbet/Jinsang-gyumyeong/pulls?q=is%3Apr+author%3Ahyebin-dev) · [기준 스냅샷 (c81c72b)](https://github.com/Silbet/Jinsang-gyumyeong/commit/c81c72b28b8c1e4b6531b46160058f9654971a24)

## 프로젝트 소개

서비스업 종사자가 음성 대화를 녹음하고 전사 내용을 직접 검토한 뒤, 양측의 행동을 같은 기준으로 평가받고 대응 방법을 확인하는 팀 프로젝트입니다. Java, Spring Boot, MySQL, Vue를 사용했습니다. 팀의 AssemblyAI 전사·Spring AI 판정 기능과 연결되는 백엔드 개발 및 검증에 참여했으며, 구현과 검토 과정에서 AI 도구도 활용했습니다.

## 주요 기여와 설계 판단

| 문제 | 담당 개선 | 근거 |
| --- | --- | --- |
| 개발·테스트 DB 연결 혼선 | Docker Compose, Flyway, JPA 저장 및 MyBatis 조건 조회 기반, 테스트용 DB 격리와 사전 연결 보호 | [#8](https://github.com/Silbet/Jinsang-gyumyeong/pull/8) |
| 인증·계정 보호 | 이메일·소셜 가입/로그인, 명시적 계정 연동, 15분 일회성 비밀번호 재설정 및 기존 세션 만료 | [#9](https://github.com/Silbet/Jinsang-gyumyeong/pull/9) |
| 타인 기록 열람·민감정보 노출 | 소유자 조건 조회, 비공개 레코드의 동일 404 응답, 판정에 사용된 검토 대본 버전 연결, no-store | [#16](https://github.com/Silbet/Jinsang-gyumyeong/pull/16) |
| 업로드·분석 재요청과 삭제 경합 | Idempotency-Key와 내용 확인, 삭제한 키 재사용 차단, 대본 버전 검증, 실패 복구 | [#25](https://github.com/Silbet/Jinsang-gyumyeong/pull/25) |
| 외부 AI 지연·서비스 재시작 | 전사·분석 요청 접수와 실행을 분리하고 MySQL 작업 접수증을 저장 | [#57](https://github.com/Silbet/Jinsang-gyumyeong/pull/57) |
| 외부 정리 지연 및 처리량 초과 | 정리와 작업 실행 스케줄러 분리, 동기·비동기 공통 동시 실행 한도 | [#77](https://github.com/Silbet/Jinsang-gyumyeong/pull/77), [#78](https://github.com/Silbet/Jinsang-gyumyeong/pull/78) |
| 원본 접근 및 외부 삭제 실패 | 비공개 객체 저장소, SHA-256, 저장 전 요청 키 선점, 삭제 재시도와 접근 차단 상태 구분 | [#33](https://github.com/Silbet/Jinsang-gyumyeong/pull/33), [#60](https://github.com/Silbet/Jinsang-gyumyeong/pull/60), [#82](https://github.com/Silbet/Jinsang-gyumyeong/pull/82) |
| 외부 API 요청량 관리 | 활성화된 단일 JVM에서 분당·동시·일일 상한, 초과 시 Retry-After 및 슬롯 반환 | [#56](https://github.com/Silbet/Jinsang-gyumyeong/pull/56), [#96](https://github.com/Silbet/Jinsang-gyumyeong/pull/96) |

## 사례 1. 외부 API 호출을 DB 기반 비동기 작업으로 분리

기존 동기 요청만으로는 외부 API 응답을 기다리는 동안 브라우저 요청이 유지되어야 했습니다. 작업 접수·실행·상태 확인을 분리했습니다.

```mermaid
flowchart LR
  U[사용자 요청] --> A[접수 트랜잭션]
  A --> J[(MySQL 작업 QUEUED)]
  A --> R[HTTP 202와 jobId]
  J --> W[정해진 수의 워커]
  W --> E[전사 및 분석]
  E --> S[완료 또는 실패 상태]
  U --> P[상태 조회]
  P --> J
```

- 접수 단계에서만 DB 게이트 행 잠금과 소유자·기록 행 잠금을 수행하며 외부 I/O를 잠금 안에서 실행하지 않습니다.
- 같은 회원·기록·대본 버전의 미완료 요청은 기존 접수증을 반환하고 버전 충돌 시 거절합니다.
- DB에서 QUEUED → RUNNING 조건부 갱신으로 작업을 선점합니다. 워커 포화 시 DB에 대기 상태를 유지합니다.
- 재시작 후 실행 중이던 요청은 무조건 외부로 재전송하지 않고 기존 작업 임대 및 저장된 결과를 조회해 상태를 정리합니다.
- 단일 서버에서 최대 실행 3개, 회원당 2개, 미완료 접수 15개 제한을 둡니다. 기존 동기 URL도 같은 실행 한도를 사용하며 포화 시 429를 반환합니다.

코드: [RecordJobs.java](https://github.com/Silbet/Jinsang-gyumyeong/blob/c81c72b28b8c1e4b6531b46160058f9654971a24/backend/src/main/java/com/jinsang/analysis/RecordJobs.java), [RecordCapacity.java](https://github.com/Silbet/Jinsang-gyumyeong/blob/c81c72b28b8c1e4b6531b46160058f9654971a24/backend/src/main/java/com/jinsang/work/RecordCapacity.java), [V15 작업 테이블](https://github.com/Silbet/Jinsang-gyumyeong/blob/c81c72b28b8c1e4b6531b46160058f9654971a24/backend/src/main/resources/db/mysql/V15__record_jobs.sql).

검증: [#57 CI](https://github.com/Silbet/Jinsang-gyumyeong/actions/runs/51120792062)에서 PR 기록상 MySQL 33건, 화면 테스트 48건 및 합성 음성 브라우저 흐름을 검증했고, [#78 CI](https://github.com/Silbet/Jinsang-gyumyeong/actions/runs/51181744472)에서 MySQL 36건과 모의 브라우저 흐름을 확인했습니다. 다중 서버 합산 제한이나 실제 공급자 장애에 대한 운영 실측은 아닙니다.

## 사례 2. 재요청·원본 저장·정보 보호

음성 업로드와 대본 보완에서 동일 요청이 다시 도착할 수 있습니다. 서버는 회원 단위 요청 키와 내용 일치를 확인하고 삭제한 키의 재사용을 차단합니다. 분석 요청의 대본 버전을 대조해 오래된 화면에서 잘못된 버전을 분석하지 않게 처리했습니다. 본인 원본만 재생·다운로드할 수 있으며 Range 요청에는 해당 구간을 반환합니다. [#25 검증](https://github.com/Silbet/Jinsang-gyumyeong/actions/runs/50738390907)은 PR 기록상 Java 일반 테스트 117건, MySQL 25건, 합성 음성 HTTPS 브라우저 1건, 프런트엔드 28건 통과를 기록했습니다.

객체 저장소는 저장 전 요청 키를 선점하고 SHA-256과 삭제 재시도 상태를 DB에 관리합니다. 실제 삭제 절차와 사용자에게 접근을 차단한 상태를 구분합니다. [#60](https://github.com/Silbet/Jinsang-gyumyeong/pull/60), [#82](https://github.com/Silbet/Jinsang-gyumyeong/pull/82), [PrivateAudioObjects.java](https://github.com/Silbet/Jinsang-gyumyeong/blob/c81c72b28b8c1e4b6531b46160058f9654971a24/backend/src/main/java/com/jinsang/recording/PrivateAudioObjects.java). AWS SDK 대역과 격리 DB로 복구·경합을 검증했으며 실버킷 물리 삭제 보장은 주장하지 않습니다.

## 사례 3. 인증 및 테스트 품질

- 같은 이메일이라는 이유만으로 소셜 계정을 자동 합치지 않으며, 사용자가 명시적으로 연결하도록 했습니다. 비밀번호 재설정은 15분 일회성 링크이며 변경 후 기존 세션을 종료합니다. [#9](https://github.com/Silbet/Jinsang-gyumyeong/pull/9)
- 가짜 우편함의 수신 알림이 비동기 send() 반환보다 빠른 시점에 발생해 불안정하던 테스트를 고정 sleep 없이 작업 종료 대기로 변경했습니다. [#69](https://github.com/Silbet/Jinsang-gyumyeong/pull/69)
- 테스트 DB는 개발 DB와 별도로 격리하고 Flyway 마이그레이션은 기존 체크섬을 보존합니다. [#8](https://github.com/Silbet/Jinsang-gyumyeong/pull/8)

## 협업 범위 및 검증 한계

팀의 STT 연동([#20](https://github.com/Silbet/Jinsang-gyumyeong/pull/20)), Spring AI Tool Calling 판정([#27](https://github.com/Silbet/Jinsang-gyumyeong/pull/27)), Railway 자동 배포([#128](https://github.com/Silbet/Jinsang-gyumyeong/pull/128))는 타 팀원 PR에서 확인되므로 개인 단독 기여로 표시하지 않습니다. 실제 모바일 기기·외부 모델 호출·운영 장애·분산 동시 처리 성능은 PR의 합성/격리 시험 결과와 구별합니다.

이 기록은 2027-01-01 기준 공개 GitHub 코드와 PR의 변경·검증 기록을 정리한 자료이며, 테스트 건수는 해당 PR 당시 결과입니다. 실제 업계 서비스의 운영 성능이나 정량적 개선율로 해석하지 않습니다.
