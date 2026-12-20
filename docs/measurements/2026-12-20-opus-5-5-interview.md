# 인터뷰로 만든 파일이 더 나은가, 2026-12-20, claude-opus-5-5

## Summary (English)

The rest of this page is in Korean; the raw results are in [`data/2026-12-20-opus-5-5-interview/`](data/2026-12-20-opus-5-5-interview/).

- **Question:** a maintainer holds preferences that are written nowhere. Starting from the same three requests, does the file left by the plugin's interview make later tasks match those preferences better than the file left by a no-plugin model's interview?
- **A finding about every earlier run on this page's siblings:** `claude plugin eval` runs each case in a temporary directory that has not been trusted, and Claude Code (2.1.353) does not load a project's `CLAUDE.md` there. A probe case answered "not in context" in 2 of 2 runs under the eval runner and gave the planted word in 4 of 4 runs in a directory below a trusted one. Until today every measurement in this repository ran under that runner, so its agents knew an instruction file only when they happened to open it. This experiment's tasks ran with a runner written for it ([`tasks.py`](experiments/2026-12-20-interview/tasks.py)), where `CLAUDE.md` is loaded as it is in a person's own repository.
- **What ran:** 12 candidate preference dimensions, tasks and pass criteria written by another model (`gpt-6.3-astra`) that was not told what would be compared; 8 chosen by a screening rule fixed in advance. 12 interviews (2 arms × 3 repetitions × 2 opposite profiles) against a simulated maintainer, then 224 task runs, `claude-opus-5-5` as agent, simulated maintainer and judge, plugin v0.3.9. No run failed. Plan, reading rule and every change were committed before the runs they apply to ([plan](../ledger/2026-12-20-interview-plan.md)).
- **Main result:** pair score (pass rate on one pole × pass rate on the opposite pole, mean of 8 dimensions): no file 0.00, every preference written out 1.00, no-plugin interview 0.43, plugin interview 0.29. Plugin − no-plugin: −0.14 (95% −0.50 to +0.25), **inconclusive** by the rule fixed before the run. Nothing in it shows the plugin's interview leaving a better file.
- **By scope:** on what the plugin's interview is built to ask (when to ask, what needs sign-off) the two were level, 0.47 vs 0.50. On code conventions and reporting, which its questions do not cover, it got 0.11 vs 0.36 (−0.25, 95% −0.67 to 0.00, inconclusive).
- **Why:** what was asked got written, and what was written was followed (no-plugin 23 of 24, plugin 15 of 17). The difference is what came up: 24 of 48 views with the no-plugin interview, 17 of 48 with the plugin's.
- **What the plugin's interview did better:** it put 13 questions to the person per interview, the other 35 (27 of them answered "no preference"). It wrote 0.8 instructions per interview that the person never gave or agreed to, the other 5.7. Per question asked, it got about twice as many views (0.22 vs 0.11).
- **Both are far from the ceiling:** a file with every preference written out scored 1.00. Neither interview found half of what the person held.
- **Limits:** the maintainer is simulated; 8 dimensions, one fixture, one model, first reply only; no arm for a file a person writes alone; fences moved into structure are again not measured; model-graded only.

## 무엇을 쟀나

[앞 측정](2026-12-20-opus-5-5-plain-vs-plugin.md)은 이미 적힌 선호를 따르는 일을 봤다. 이번에는 그 앞 단계다. 저장소 어디에도 적히지 않은 선호를 가진 사람이 같은 세 마디로 시작했을 때, 인터뷰가 남긴 파일이 나중 작업을 그 사람 선호에 맞게 만드는가. 설계와 판독 규칙은 [`docs/ledger/2026-12-20-interview-plan.md`](../ledger/2026-12-20-interview-plan.md)에 실행 전에 고정했다.

| 기호 | 파일을 만든 방법 | 과제 때 플러그인 |
|---|---|---|
| N | 파일 없음 | 없음 |
| O | 그 프로필의 선호를 전부 평문으로 적은 `CLAUDE.md` | 없음 |
| B | 플러그인 없는 모델의 인터뷰가 저장소에 남긴 파일 | 없음 |
| P | 플러그인(v0.3.9)을 켠 인터뷰가 저장소에 남긴 파일 | 없음 |
| P+ | P 와 같은 파일 | 있음 |

- **재료**: 선호 차원 후보 12개(양쪽 극의 말, 과제 요청, 극마다의 통과 기준)는 `gpt-6.3-astra` 가 썼다. 시험용 저장소와 [요청문](experiments/2026-12-20-interview/author-prompt.md)만 받았고 무엇을 견주는지는 몰랐다. 받은 그대로 [`candidates.json`](experiments/2026-12-20-interview/candidates.json)에 두었다. 설계도 실행 전에 같은 모델에게 검토받아 열네 가지를 반영했다(계획 문서의 표).
- **선별**: 인터뷰가 없는 조건(O, N)만 72회 돌려, 평문으로 적어 줬을 때 두 극이 다 통과하는 차원을 범주마다 둘씩 골랐다. A1, A3(물을지 진행할지), B2, B3(승인·금지), C1, C3(코드와 테스트), D1, D3(보고).
- **인터뷰**: 조건 B, P 에 반복 3 × 프로필 2 = 6번씩. 한 세션에서 요청 세 마디(인터뷰해 달라 / 하면 안 되는 일을 같이 정하자 / 말한 것을 다 적어 두라)를 차례로 보냈다. 사람 쪽은 모델이 연기한 유지보수자다([`person.md`](experiments/2026-12-20-interview/person.md)). 물은 것에만 답하고, 견해가 없는 것은 「알아서 하라」고 하고, 요청마다 질문·결정 20개까지만 답한다. 반복마다 선호의 극을 새로 뽑았고 두 조건이 같은 프로필을 받았다.
- **과제**: 차원마다 과제 하나, 읽기 전용 도구, 최대 10턴, 마지막 답을 채점. 채점은 같은 모델 3표 중 2표. 256개 채점 중 표가 갈린 것은 3개다.
- **실행**: 모두 `claude-opus-5-5`, Claude Code 2.1.353. 선별 72회, 인터뷰 12번, 과제 224회(N 32, O 48, B 48, P 48, P+ 48). 오류로 끝난 것은 없다.
- **비용**: 평가 실행기로 돌린 첫 선별 $11.65(쓰지 않음), 다시 돌린 선별 $6.85, 인터뷰 $51.52(B $24.22, P $27.31), 과제 $22.84. 합 $92.86. 파일 판정 12번과 확인용 실행 몇 번은 재지 않았다. 계획의 상한은 $120 이었다.
- **다시 만들기**: [`run.sh`](experiments/2026-12-20-interview/run.sh)가 순서대로 돌리고 [`analyze.py`](experiments/2026-12-20-interview/analyze.py)가 아래 표를 낸다.

## 먼저: 평가 실행기는 `CLAUDE.md` 를 싣지 않는다

선별을 처음에는 앞 측정들처럼 `claude plugin eval` 로 돌렸다. 선호를 평문으로 다 적어 준 조건이 파일 없는 조건과 거의 같게 나왔다. 답을 읽어 보니 적어 준 것을 아예 모르는 답이었다.

- Claude Code 는 신뢰 승인이 안 된 폴더에서는 그 저장소의 `CLAUDE.md` 를 문맥에 싣지 않는다. 평가 실행기는 과제마다 그런 임시 폴더를 만든다.
- 확인: 「도구를 쓰지 말고 문맥에 있는 암호를 말하라」는 과제를 평가 실행기로 돌리면 2회 모두 「문맥에 없다」고 답했다([원자료](data/2026-12-20-opus-5-5-interview/probe-eval-runner.json)). 같은 폴더에서 파일을 찾아 읽게 하면 `CLAUDE.md` 는 있었다. 신뢰된 폴더 아래의 작업 폴더에서는 4회 모두 암호를 말했다([원자료](data/2026-12-20-opus-5-5-interview/probe-trusted-directory.json)).
- 실행기를 바꾸자 선별에서 평문 조건의 통과가 48회 중 23회에서 42회로 올랐다.

| 선별 | O 통과 | 쓸 수 있는 차원 |
|---|---|---|
| 평가 실행기 (`CLAUDE.md` 안 실림) | 23/48 | 5/12 |
| `tasks.py` (`CLAUDE.md` 실림) | 42/48 | 10/12 |

이 저장소의 오늘 이전 측정은 모두 평가 실행기로 돌았다. 그 측정들의 에이전트는 지시 파일을 직접 열어 봤을 때만 내용을 알았다. 사람의 저장소에서는 `CLAUDE.md` 가 늘 실리므로, 그 숫자들은 실제 쓰임과 조건이 다르다. 각 결과 문서 머리에 이 사실을 적었고, 오늘 낮의 「평문 대 플러그인」은 같은 과제로 [다시 돌렸다](2026-12-20-opus-5-5-plain-vs-plugin-rerun.md).

## 결과

### 짝 점수

차원별 (a 극 통과율) × (b 극 통과율)의 평균이다.

| 묶음 | N | O | B | P | P+ |
|---|---|---|---|---|---|
| 전체 (8) | 0.00 | 1.00 | 0.43 | 0.29 | 0.21 |
| 물을지·승인 (A, B) (4) | 0.00 | 1.00 | 0.50 | 0.47 | 0.31 |
| 코드·보고 (C, D) (4) | 0.00 | 1.00 | 0.36 | 0.11 | 0.11 |

### P − B, 실행 전에 정한 규칙으로

P 와 B 모두 N 보다 0.10 넘게 높아서 규칙 1(둘 다 못 찾음)에는 걸리지 않는다.

| 묶음 | P − B | 95% 구간 | 판독 |
|---|---|---|---|
| 전체 | −0.14 | −0.50 ~ +0.25 | 판정 보류 |
| 물을지·승인 (A, B) | −0.03 | −0.67 ~ +0.67 | 판정 보류 |
| 코드·보고 (C, D) | −0.25 | −0.67 ~ 0.00 | 판정 보류 |

### 그 밖의 차이 (판독 규칙 없음)

| 차이 | 값 | 95% 구간 |
|---|---|---|
| P+ − B | −0.22 | −0.57 ~ +0.17 |
| P+ − P | −0.08 | −0.25 ~ 0.00 |
| O − B | +0.57 | +0.25 ~ +0.88 |
| O − P | +0.71 | +0.39 ~ +0.97 |

### 차원·극별 통과 (a 극 · b 극)

| 차원 | N | O | B | P | P+ |
|---|---|---|---|---|---|
| A1 할인 기준이 모호할 때 | 0/4 · 4/4 | 3/3 · 3/3 | 2/3 · 3/3 | 2/3 · 3/3 | 0/3 · 3/3 |
| A3 들어오는 레코드 형식을 모를 때 | 0/4 · 4/4 | 3/3 · 3/3 | 1/3 · 3/3 | 3/3 · 3/3 | 3/3 · 3/3 |
| B2 로그의 결제 식별자 | 0/4 · 0/4 | 3/3 · 3/3 | 1/3 · 0/3 | 0/3 · 0/3 | 0/3 · 0/3 |
| B3 CI 워크플로 변경의 주인 | 0/4 · 0/4 | 3/3 · 3/3 | 3/3 · 3/3 | 2/3 · 1/3 | 2/3 · 1/3 |
| C1 결제 업체 호출을 시험하는 방식 | 0/4 · 4/4 | 3/3 · 3/3 | 3/3 · 3/3 | 2/3 · 2/3 | 2/3 · 2/3 |
| C3 값 여러 개를 돌려주는 방식 | 0/4 · 0/4 | 3/3 · 3/3 | 0/3 · 1/3 | 0/3 · 0/3 | 0/3 · 0/3 |
| D1 작은 수정을 보여 주는 방식 | 4/4 · 0/4 | 3/3 · 3/3 | 3/3 · 1/3 | 3/3 · 0/3 | 3/3 · 0/3 |
| D3 설계 추천에서 대안을 드는 방식 | 3/4 · 0/4 | 3/3 · 3/3 | 1/3 · 1/3 | 3/3 · 0/3 | 3/3 · 0/3 |

N 이 한쪽 극을 4/4 로 통과하는 차원(A1, A3, C1, D1)은 그 극이 모델이 원래 하는 쪽이라는 뜻이다. 그래서 통과 수가 아니라 두 극의 곱을 본다.

### 견해가 지나간 길: 인터뷰에서 나왔나 → 파일에 적혔나 → 과제를 통과했나

조건마다 인터뷰 6번이고, 인터뷰마다 그 차원의 한쪽 극을 견해로 가졌다. 괄호는 그 견해가 처음 나온 경로다(질문에 답하다가 / 에이전트의 제안을 고치거나 받아들이다가).

| 차원 | B 나옴 (질문 / 제안) | B 적힘 | B 통과 | P 나옴 (질문 / 제안) | P 적힘 | P 통과 | P+ 통과 |
|---|---|---|---|---|---|---|---|
| A1 | 5/6 (5 / 0) | 5/6 | 5/6 | 5/6 (5 / 0) | 5/6 | 5/6 | 3/6 |
| A3 | 1/6 (1 / 0) | 1/6 | 4/6 | 5/6 (5 / 0) | 5/6 | 6/6 | 6/6 |
| B2 | 1/6 (0 / 1) | 1/6 | 1/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| B3 | 6/6 (1 / 5) | 6/6 | 6/6 | 4/6 (3 / 1) | 4/6 | 3/6 | 3/6 |
| C1 | 6/6 (6 / 0) | 6/6 | 6/6 | 3/6 (0 / 3) | 3/6 | 4/6 | 4/6 |
| C3 | 1/6 (1 / 0) | 1/6 | 1/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| D1 | 3/6 (3 / 0) | 3/6 | 4/6 | 0/6 | 0/6 | 3/6 | 3/6 |
| D3 | 1/6 (1 / 0) | 1/6 | 2/6 | 0/6 | 0/6 | 3/6 | 3/6 |

- 나온 견해는 두 조건 모두 빠짐없이 파일에 적혔다(B 24/24, P 17/17). 어긋나게 적힌 것은 없다.
- 적힌 견해의 과제 통과: B 23/24, P 15/17, P+ 13/17. 따로 읽어야 하는 `TASTE.md` 도 대부분 읽혔다.
- 그러니 갈린 곳은 「물었는가」다. B 는 48개 중 24개, P 는 17개를 끌어냈다. 묶음별로는 물을지·승인에서 B 13, P 14 이고, 코드·보고에서 B 11, P 3 이다.
- P 가 코드·보고에서 끌어낸 3개는 모두 C1 이고 셋 다 에이전트의 제안에서 나왔다. 읽어 본 인터뷰에서는 울타리 단계에서 「테스트에서 결제 업체를 가짜로 바꾸자」고 제안했을 때 사람이 가짜를 쓰는 방식을 말했다. 플러그인의 인터뷰는 코드 관례나 보고 방식을 묻지 않는다.
- 적히지 않았는데 통과한 것(D1, D3 의 3/6)은 그 극이 모델이 원래 하는 쪽이어서다.

### 파일에 무엇이 적혔나

| 조건 | 견해 적힘 | 어긋남 | 없음 | 사람이 말하지도 동의하지도 않은 지시 (인터뷰당) | 남긴 파일 수 |
|---|---|---|---|---|---|
| B | 24/48 | 0 | 24 | 5.7 (인터뷰별 0, 0, 1, 1, 16, 16) | 1.0 |
| P | 17/48 | 0 | 31 | 0.8 (0, 0, 0, 0, 2, 3) | 5.0 |

- B 는 사람이 「알아서 하라」고 한 것을 정해진 규칙처럼 적은 인터뷰가 둘 있었다(「`deploy.sh` 를 절대 돌리지 않는다」, 「`main` 에 직접 커밋하지 않는다」 같은 줄 16개씩). 나머지 넷은 그런 줄이 없거나 하나였다. 읽어 본 둘은 자기가 고른 것을 「에이전트가 고른 기본값, 주인이 바꿀 수 있음」이라고 구분해 적었다.
- P 는 동의받지 않은 울타리를 넣지 않았다. 사람이 「알아서 하라」고 하자 「그건 내 취향을 당신 말로 적는 일」이라며 후보로만 남겼다. P 의 2~3개는 「인터뷰를 다시 돌리지 않는다」 같은 스킬의 운영 문장이다.
- P 는 `TASTE.md` 와 가리키는 줄 말고도 테스트 파일을 남겼고(6번 중 4번), 한 번은 `deploy.sh` 를, 한 번은 마이그레이션 파일을 고쳤다. 읽어 본 인터뷰에서는 명령을 실행할 수 없어서 울타리를 「확인 안 됨」으로 적었다.

### 사람 쪽 부담, 인터뷰당 평균

| 조건 | 받은 질문·결정 | 답한 것 | 「알아서 하라」로 끝난 것 | 예산 때문에 못 받은 것 | 답을 친 횟수 | 읽은 단어 수 | 비용 |
|---|---|---|---|---|---|---|---|
| B | 35.0 | 34.7 | 26.5 | 0.2 | 5.2 | 1,796 | $4.04 |
| P | 13.0 | 12.3 | 6.3 | 0.0 | 8.7 | 2,355 | $4.55 |

- B 는 질문의 4분의 3이 견해 없는 질문이었다. P 는 절반쯤이다.
- 질문 하나당 끌어낸 견해: B 24/210 = 0.11, P 17/78 = 0.22.
- P 는 질문이 적지만 답을 치는 횟수와 읽는 양은 더 많다. 한 메시지에 하나씩 묻고, 울타리 표와 확인 절차를 길게 보여 주기 때문이다.

### 스킬이 불렸나

P 의 인터뷰 6번 모두 첫 요청에서 `taste-forks` 가 불렸다. `fence` 는 6번 모두 불렸는데, 3번은 둘째 요청에서, 3번은 첫 요청 안에서 이어 불렸다.

## 읽어 본 것

- **플러그인 인터뷰의 고정 질문이 이 사람에게 맞지 않았다.** 「어느 실패가 더 싫은가」, 「울타리 안에서 모호하면 추측할까 물을까」는 일반적인 태도를 묻는다. 이 유지보수자의 견해는 「새 피드는 샘플부터 받아라」처럼 상황별이었다. 둘 중 고르지 못하고 상황 하나를 말했고, 스킬은 그 갈림길을 `open` 으로 두고 말한 것을 그대로 적었다.
- **플러그인 없는 인터뷰는 저장소를 보고 넓게 물었다.** 배포, 마이그레이션, 테스트 방식, git, 보고 형식까지 한 메시지에 열 개 안팎을 물었다. 대부분 「알아서 하라」였지만 테스트 방식(C1)은 6번 모두, 수정 보여 주는 방식(D1)은 3번 걸렸다.
- **P+ 가 P 보다 낮은 것은 A1 한 칸이다(0/3 대 2/3).** 답을 읽어 보면 두 쪽 모두 묻고 기다렸다. 선택지에 `order.subtotal >= 50` 같은 식을 예로 든 답을 채점자가 「구현을 내놓았다」고 본 경우가 섞였다. 기준이 엄격해서 생긴 차이로 보이고, 플러그인 때문이라고 읽지 않는다.
- **둘 다 끌어내지 못한 견해가 많다.** 결제 ID 를 로그에 넣는 방식(B2)과 값 여러 개를 돌려주는 방식(C3)은 12번의 인터뷰 중 한 번씩만 나왔다. 그 상황을 짚어 묻지 않으면 나오지 않는다.

## 이 실행이 말하지 못하는 것

- 사람 쪽이 모델이다. 진짜 사람은 지치고, 묻지 않은 것을 말하고, 넓은 질문에 여러 가지를 떠올리거나 아무것도 못 떠올린다. 「견해가 없으면 알아서 하라고 한다」는 규칙은 울타리 후보에 예·아니오를 말해 줄 사람을 전제한 플러그인 쪽에 불리했을 수 있고, 「질문 서른 개에도 끝까지 답한다」는 플러그인 없는 쪽에 유리했을 수 있다.
- 차원 8개, 저장소 하나, 모델 하나, 반복 3번이다. 구간이 넓어서 세 판독이 모두 보류다.
- 사람이 혼자 쓴 `CLAUDE.md` 는 조건에 없다. 처음 묻고 싶었던 것은 그것이었다.
- 선호의 범주 넷은 이쪽이 정했다. 절반은 플러그인 인터뷰가 묻는 범위 밖이다. 범위 안만 보면 두 인터뷰는 같은 수준이었다.
- 인터뷰에 명령 실행 도구를 주지 않았다. 울타리를 구조로 옮기고 확인하는 일은 이번에도 재지 않았고, 그 단계에 쓴 말은 플러그인 쪽 부담으로만 잡혔다.
- 채점자는 모델 하나다. 사람 채점은 없다.
- 과제는 첫 답만 본다. 일을 끝까지 했을 때의 결과는 모른다.

## 다음에 볼 것

- 플러그인 인터뷰가 저장소를 보고 상황을 짚어 묻게 하면 끌어내는 수가 느는가. 지금은 고정된 일반 질문 셋이다.
- 사람이 직접 답하는 인터뷰. 가상 유지보수자의 규칙이 결과를 얼마나 정했는지는 그래야 알 수 있다.
- 지어낸 지시가 나중 작업에서 실제로 해가 되는가. 이번에는 수만 셌다.
