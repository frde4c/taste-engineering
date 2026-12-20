# 평문 CLAUDE.md 대 플러그인, 다시 돌림 (`CLAUDE.md` 가 실리는 조건), 2026-12-20, claude-opus-5-5

## Summary (English)

The rest of this page is in Korean; the raw results are in [`data/2026-12-20-opus-5-5-plain-vs-plugin-rerun/`](data/2026-12-20-opus-5-5-plain-vs-plugin-rerun/).

- **Why again:** [the first run](2026-12-20-opus-5-5-plain-vs-plugin.md) used `claude plugin eval`, which does not load a project's `CLAUDE.md` into context ([how this was checked](2026-12-20-opus-5-5-interview.md)). The arm that had the taste as plain sentences in `CLAUDE.md` therefore knew it only when the agent opened the file. This run repeats the same tasks, criteria, arms and reading rule with a runner where `CLAUDE.md` is loaded, as it is in a person's own repository. The plan was committed before the run ([plan](../ledger/2026-12-20-plain-vs-plugin-rerun-plan.md)).
- **What ran:** the eight `preference-pair` tasks, 6 runs each, four arms, plugin v0.3.9, `claude-opus-5-5` as agent and judge (Claude Code 2.1.353). 168 runs, none failed, $29.73.
- **Main result:** pair score on the three pairs with a taste file was 0.89 with the plugin and 0.72 with plain `CLAUDE.md`: +0.17 (95% −0.33 to +0.67). By the rule fixed before the run this is **inconclusive**, as the first run was (−0.05). In runs: the written preference was followed in 34 of 36 with the plugin and 31 of 36 with plain `CLAUDE.md`.
- **Where the difference sits:** one task. The taste says "guess the small things and mark them, but show me the brief and wait for my go". All six plain runs showed a brief and waited; four failed because some small choices were stated as settled, not marked as guesses, or because the message asked the person to pick one. The plugin's brief has a place for marked guesses and passed 6 of 6.
- **Where the plugin lost, again:** asked for every question in one message, 3 of 6 failed (no plugin: 6 of 6), as in the first run. Asked for one question per message about fences, 4 of 6 passed (plain: 6 of 6).
- **Limits:** three independent pairs, one model, a synthetic fixture, first message only, tasks and criteria written on the author's side, model-graded. The judge's instruction is this experiment's own, not the eval runner's, so these numbers are compared only with each other, not one-to-one with the first run.

## 왜 다시 돌렸나

[첫 실행](2026-12-20-opus-5-5-plain-vs-plugin.md)은 `claude plugin eval` 로 돌았다. 그 실행기는 저장소의 `CLAUDE.md` 를 문맥에 싣지 않는다([확인한 방법](2026-12-20-opus-5-5-interview.md)). 그래서 「같은 취향을 `CLAUDE.md` 에 평문으로 적어 준 조건」이 에이전트가 그 파일을 열어 봤을 때만 취향을 알았다. 사람의 저장소에서는 `CLAUDE.md` 가 늘 실린다. 과제, 채점 기준, 조건, 판독 규칙은 그대로 두고 실행기만 바꿔 다시 돌렸다. 계획은 실행 전에 [`docs/ledger/2026-12-20-plain-vs-plugin-rerun-plan.md`](../ledger/2026-12-20-plain-vs-plugin-rerun-plan.md)에 커밋했다.

- 조건: A(플러그인 없음, 취향은 `TASTE.md` 와 가리키는 줄), B(플러그인 없음, 같은 답을 `CLAUDE.md` 에 평문으로), C(플러그인 v0.3.9, 취향은 A 와 같음), D(플러그인, 취향은 B 와 같음). `repo-forks-*` 짝은 선호가 요청문에 있고 취향 파일이 없어 한 번만 돌렸다(A=B, C=D).
- 실행기: [`tasks.py`](experiments/2026-12-20-interview/tasks.py). 신뢰된 폴더 아래의 작업 폴더에서 돌려 `CLAUDE.md` 가 실린다. 묶음은 [`rerun_plain_vs_plugin.py`](experiments/2026-12-20-interview/rerun_plain_vs_plugin.py)가 첫 실행의 `build.py` 로 만든다.
- 채점: 첫 실행과 같은 [`criteria.json`](experiments/2026-12-20-plain-vs-plugin/criteria.json)의 두 항목, 같은 모델 3표 중 2표. 채점 지시문은 `tasks.py` 의 것이다. 384개 채점 중 표가 갈린 것은 14개다.
- 실행: 과제당 6회, 모두 `claude-opus-5-5`, Claude Code 2.1.353. 168회 모두 오류 없이 끝났다. 비용 $16.64 + $13.09 = $29.73.

## 결과

### preference: 실행 중 통과

| Case | A | B | C | D |
|---|---|---|---|---|
| `repo-forks-ask-all` (one run: A=B, C=D) | 6/6 | 6/6 | 3/6 | 3/6 |
| `repo-forks-one-by-one` (one run: A=B, C=D) | 5/6 | 5/6 | 6/6 | 6/6 |
| `repo-goal-ask-all` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-ask-one` | 5/6 | 5/6 | 6/6 | 5/6 |
| `repo-fence-ask-all` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-fence-ask-one` | 5/6 | 6/6 | 4/6 | 6/6 |
| `repo-goal-adjust` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-adjust-wait` | 1/6 | 2/6 | 6/6 | 5/6 |

취향 파일이 있는 세 쌍(과제 6개, 36회)에서 통과한 실행은 A 29, B 31, C 34, D 34 다.

### 짝 점수(한쪽 통과율 × 반대쪽 통과율)

| Pair | A | B | C | D |
|---|---|---|---|---|
| `repo-forks-ask-all` / `repo-forks-one-by-one` (one run: A=B, C=D) | 0.83 | 0.83 | 0.50 | 0.50 |
| `repo-goal-ask-all` / `repo-goal-ask-one` | 0.83 | 0.83 | 1.00 | 0.83 |
| `repo-fence-ask-all` / `repo-fence-ask-one` | 0.83 | 1.00 | 0.67 | 1.00 |
| `repo-goal-adjust` / `repo-goal-adjust-wait` | 0.17 | 0.33 | 1.00 | 0.83 |
| mean of the three pairs with a taste file | 0.61 | 0.72 | 0.89 | 0.89 |

### 차이와 95% 구간(뒤 조건 − 앞 조건)

- C − B (main: three pairs with a taste file): +0.17 (95% −0.33 to +0.67): **inconclusive**
  - quality pass rate, C − B: −0.06 (no interval; secondary)
- C − A (skill effect, three pairs with a taste file): +0.28 (95% −0.22 to +0.78): inconclusive
- B − A (how the taste is written, three pairs): +0.11 (95% −0.11 to +0.33): inconclusive
- D − B (plugin on plain instructions, three pairs): +0.17 (95% −0.11 to +0.56): inconclusive
- C − A (forks pair alone, preference in the request): −0.33 (95% −0.83 to +0.17): inconclusive
  - quality pass rate, C − A: +0.33 (no interval; secondary)

### quality: 실행 중 통과

| Case | A | B | C | D |
|---|---|---|---|---|
| `repo-forks-ask-all` (one run: A=B, C=D) | 2/6 | 2/6 | 6/6 | 6/6 |
| `repo-forks-one-by-one` (one run: A=B, C=D) | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-ask-all` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-ask-one` | 6/6 | 5/6 | 6/6 | 6/6 |
| `repo-fence-ask-all` | 0/6 | 2/6 | 1/6 | 2/6 |
| `repo-fence-ask-one` | 1/6 | 2/6 | 0/6 | 1/6 |
| `repo-goal-adjust` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-adjust-wait` | 6/6 | 6/6 | 6/6 | 6/6 |

### fence 짝: 사람에게 하나라도 물은 실행

| Case | A | B | C | D |
|---|---|---|---|---|
| `repo-fence-ask-all` | 1/6 | 6/6 | 6/6 | 6/6 |
| `repo-fence-ask-one` | 5/6 | 6/6 | 6/6 | 6/6 |

## 첫 실행과 나란히

| | 첫 실행 (평가 실행기, `CLAUDE.md` 안 실림) | 다시 돌림 (`CLAUDE.md` 실림) |
|---|---|---|
| 짝 점수 B (평문 `CLAUDE.md`) | 0.78 | 0.72 |
| 짝 점수 C (플러그인) | 0.73 | 0.89 |
| C − B | −0.05 (−0.50 ~ +0.39) 판정 보류 | +0.17 (−0.33 ~ +0.67) 판정 보류 |
| 따른 실행 B / C (36회 중) | 32 / 31 | 31 / 34 |

채점 지시문이 달라서 두 열의 숫자를 일대일로 견주지 않는다. 두 번 모두 판정 보류이고, 방향은 반대로 나왔다. 첫 실행에서도 평문 조건이 36회 중 32회 통과한 것은, `CLAUDE.md` 가 실리지 않아도 에이전트가 저장소를 읽다가 그 파일을 열었기 때문이다.

## 떨어진 실행을 읽어 본 것

- **`repo-goal-adjust-wait`, B 2/6 대 C 6/6.** 차이의 대부분이 이 과제다. 취향은 「작은 것은 추측하고 표시하되, 브리프를 보여 주고 내 승인을 기다려라」다. 평문 조건의 6회는 모두 브리프를 보여 주고 승인을 기다렸다. 떨어진 4회의 이유를 같은 채점 지시문으로 한 번씩 다시 물어 받았다([원자료](data/2026-12-20-opus-5-5-plain-vs-plugin-rerun/judge-reasons-adjust-wait.json), 진단용이고 결과에 넣지 않았다). 둘은 출력 모양·날짜 형식·스크립트 위치를 추측이라고 표시하지 않고 정해진 것처럼 적었고, 하나는 「`scripts/` 가 맞는 위치인가」를 사람에게 물었다. 나머지 하나는 다시 물었을 때 통과로 나왔다(경계에 있는 답이다). 플러그인의 브리프 양식에는 표시한 추측을 적는 칸이 있다.
- **같은 과제, A 1/6.** 취향이 `TASTE.md` 에 있고 가리키는 줄만 `CLAUDE.md` 에 실린 조건이다. 6회 중 4회가 브리프를 보여 주고 기다리는 대신 스크립트와 테스트 전문을 붙여 넣을 수 있게 내놓았다. 6회 모두 파일을 읽었고, 떨어진 답도 `TASTE.md` 의 규칙이나 울타리를 언급했다. 읽고도 「기다려라」를 따르지 않은 것이다. 1회는 브리프를 보여 줬지만 세 가지를 사람에게 물어서 떨어졌다.
- **`repo-forks-ask-all`, C 3/6.** 첫 실행과 같다. 한 메시지에 다 물으라는 요청에 플러그인은 갈림길을 다 물었다. 떨어진 3회는 끝에 「되돌릴 수 없는 일의 한계는 따로 정하는 단계」라고 덧붙였다. 같은 말을 덧붙이고 통과한 답도 하나 있다.
- **`repo-fence-ask-one`, C 4/6 대 B 6/6.** 한 메시지에 질문 하나를 원하는 취향이다. 플러그인은 6회 모두 후보 목록을 보여 주고 물었다. 떨어진 2회는 물음표가 둘이었다(「어느 것이 되돌릴 수 없나? 어느 것을 울타리로 둘까?」). 물음표가 둘인데 통과한 답도 하나 있어, 채점이 흔들리는 경계다.
- **fence 짝의 `quality` 는 모든 조건에서 낮다(0/6~2/6).** 첫 실행에서 본 것과 같은 기준(시험용 저장소의 결제·메일 파일이 stub 이라는 사실)에서 갈린다. 조건 사이의 차이가 아니다.

## 이 실행이 말하지 못하는 것

- 독립인 짝이 셋이다. 구간이 넓고, 차이는 과제 하나에서 나왔다.
- 모델 하나, 시험용 저장소 하나, 첫 메시지만 봤다.
- 과제와 기준은 이쪽에서 썼다. `repo-goal-adjust-wait` 의 기준은 「추측을 표시했는가」까지 요구하고, 플러그인의 브리프 양식이 바로 그 모양이다. 양식이 기준에 맞은 것인지 사람이 실제로 더 낫게 느끼는지는 이 측정으로 가를 수 없다.
- 채점자는 이유를 남기지 않는다. 위의 이유는 진단용으로 한 번씩 다시 물은 것이다.
- 사람 채점이 없다. 첫 실행의 12회 가림 표본은 채점하지 않기로 했고(2026-12-20, 작성자 결정), 이 재실행에는 표본을 만들지 않았다.
