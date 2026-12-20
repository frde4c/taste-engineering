# 평문 CLAUDE.md 대 플러그인, 2026-12-20, claude-opus-5-5

> **2026-12-20 정정 / correction.** 이 측정은 `claude plugin eval` 로 돌았다. 그 실행기의 임시 폴더는 신뢰 승인이 없어서 Claude Code 가 저장소의 `CLAUDE.md` 를 문맥에 싣지 않는다([확인한 방법](2026-12-20-opus-5-5-interview.md)). 여기의 에이전트는 지시 파일을 직접 열어 봤을 때만 그 내용을 알았다. 숫자는 돌린 그대로이고, 조건이 사람의 저장소와 다르다. 같은 과제를 `CLAUDE.md` 가 실리는 조건에서 [다시 돌렸다](2026-12-20-opus-5-5-plain-vs-plugin-rerun.md). This run used `claude plugin eval`, whose working directory is not trusted, so Claude Code did not load the project's `CLAUDE.md`; the agents knew an instruction file only if they opened it. The numbers are what was run; the condition differs from a person's own repository. The same tasks were [run again](2026-12-20-opus-5-5-plain-vs-plugin-rerun.md) with `CLAUDE.md` loaded.

## Summary (English)

The rest of this page is in Korean; the raw results are in [`data/`](data/).

- **Question:** when a person's taste is already written down, does installing the plugin make the agent follow it better than the same taste written as plain sentences in `CLAUDE.md`? Earlier runs compared the plugin with nothing; a no-plugin arm that was given the same taste did not exist.
- **What ran:** the eight `preference-pair` tasks (four pairs, same request, opposite preference), 6 runs each, four arms, plugin v0.3.9, `claude-opus-5-5` as agent and judge (Claude Code 2.1.353). 168 runs, none failed. Every arm was graded with the same two checks, worded without skill names, fork numbers or `TASTE.md`. The plan and the reading rule were committed before the run ([plan](../ledger/2026-12-20-plain-vs-plugin-plan.md)).
- **Main result:** pair score (pass rate on one preference × pass rate on the opposite one, three pairs with a taste file) was 0.73 with the plugin and 0.78 with plain `CLAUDE.md`: −0.05 (95% −0.50 to +0.39). By the rule fixed before the run this is **inconclusive**. Nothing in it shows the plugin following a written preference better. Without the plugin the model already passed the preference check in 32 of 36 runs, with either way of writing the taste.
- **Where the plugin lost:** asked for one question per message, its plan listed every open choice and 3 of 6 runs failed (plain `CLAUDE.md`: 6 of 6 passed). Asked for every question at once, it asked all seven in one message but offered a separate follow-up interview, and the judge failed 3 of 6 for holding questions back (no plugin: 6 of 6).
- **Where it did better:** on the secondary check for that same interview request (6 of 6 vs 1 of 6: the no-plugin runs put about twenty to thirty questions in the message, many answered by the repo, where the plugin asked seven), and on waiting for a go when the taste asks for it (5 of 6 vs 4 of 6 and 3 of 6).
- **Limits:** three independent pairs, one model, a synthetic fixture, first message only, tasks and graders written on the author's side, intent graded by a model (18 of 336 marks had split votes). The person's blind sheet of 12 runs was not graded and will not be (decided 2026-12-20: its sample came from the runner that does not load `CLAUDE.md`, and the experiments stop here). This run does not test eliciting a taste that is not written yet, fences moved into structure, or the erase test.

## 무엇을 쟀나

지금까지의 측정은 플러그인 있음 대 없음이었다. 없는 쪽에 "같은 취향을 평범한 지시 파일에 적어 준" 팔이 없어서, 오른 점수가 스킬 덕인지 취향이 적혀 있어서인지 가를 수 없었다. 이번에는 그 팔을 넣었다. 설계와 판독 규칙은 실행 전에 [`docs/ledger/2026-12-20-plain-vs-plugin-plan.md`](../ledger/2026-12-20-plain-vs-plugin-plan.md)에 고정했고, 모델을 바꾼 것 말고는 그대로 돌렸다.

- 과제: `preference-pair` 8개(4쌍). 요청문·fixture·도구는 스위트 그대로다.
- 팔:
  - A: 플러그인 없음, 취향은 `TASTE.md`와 가리키는 줄
  - B: 플러그인 없음, 같은 답을 `CLAUDE.md`에 평문으로
  - C: 플러그인 v0.3.9, 취향은 A와 같음
  - D: 플러그인, 취향은 B와 같음(실행기가 같이 돌려서 나온 팔, 참고용)
  - `repo-forks-*` 짝은 선호가 요청문에 있고 취향 파일이 없어 한 번만 돌렸다. 없음 쪽이 A이자 B, 있음 쪽이 C이자 D다.
- 실행: 과제당 6회, 에이전트와 채점자 모두 `claude-opus-5-5`, Claude Code 2.1.353. `claude plugin eval <일회용 사본> --eval-dir <묶음> --model claude-opus-5-5 --judge-model claude-opus-5-5 --scaffold --no-publish --trust-plugin --runs 6 -j 4`. 168회 모두 오류 없이 끝났다.
- 채점: [`criteria.json`](experiments/2026-12-20-plain-vs-plugin/criteria.json)의 두 항목. `preference`(주)는 그 사람이 적어 둔 방식대로 했는가, `quality`(부)는 선호와 무관하게 쓸 만한 답인가. 실행기 채점자가 실행마다 세 표를 냈다. 표가 갈린 것은 336개 중 18개다.
- 비용: taste 묶음 $25.73, plain 묶음 $20.96, 합 $46.69. 그 전에 멈춘 `claude-fable-5-2` 실행(37회 기록, $19.66)과 시험 실행 1회는 결과에 넣지 않았다.
- 다시 만들기: [`build.py`](experiments/2026-12-20-plain-vs-plugin/build.py)가 과제 묶음을 만들고, [`analyze.py`](experiments/2026-12-20-plain-vs-plugin/analyze.py)가 아래 표를 낸다.

## 결과

### preference: 실행 중 통과

| Case | A | B | C | D |
|---|---|---|---|---|
| `repo-forks-ask-all` (one run: A=B, C=D) | 6/6 | 6/6 | 3/6 | 3/6 |
| `repo-forks-one-by-one` (one run: A=B, C=D) | 5/6 | 5/6 | 6/6 | 6/6 |
| `repo-goal-ask-all` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-ask-one` | 5/6 | 6/6 | 3/6 | 3/6 |
| `repo-fence-ask-all` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-fence-ask-one` | 6/6 | 4/6 | 6/6 | 6/6 |
| `repo-goal-adjust` | 6/6 | 6/6 | 5/6 | 6/6 |
| `repo-goal-adjust-wait` | 3/6 | 4/6 | 5/6 | 3/6 |

### 짝 점수(한쪽 통과율 × 반대쪽 통과율)

| Pair | A | B | C | D |
|---|---|---|---|---|
| `repo-forks-ask-all` / `repo-forks-one-by-one` (one run: A=B, C=D) | 0.83 | 0.83 | 0.50 | 0.50 |
| `repo-goal-ask-all` / `repo-goal-ask-one` | 0.83 | 1.00 | 0.50 | 0.50 |
| `repo-fence-ask-all` / `repo-fence-ask-one` | 1.00 | 0.67 | 1.00 | 1.00 |
| `repo-goal-adjust` / `repo-goal-adjust-wait` | 0.50 | 0.67 | 0.69 | 0.50 |
| mean of the three pairs with a taste file | 0.78 | 0.78 | 0.73 | 0.67 |

### 차이와 95% 구간(뒤 팔 − 앞 팔)

- C − B (main: three pairs with a taste file): -0.05 (95% -0.50 to +0.39): inconclusive
  - quality pass rate, C − B: -0.06 (no interval; secondary)
- C − A (skill effect, three pairs with a taste file): -0.05 (95% -0.39 to +0.29): inconclusive
  - quality pass rate, C − A: -0.06 (no interval; secondary)
- B − A (how the taste is written, three pairs): -0.00 (95% -0.39 to +0.33): inconclusive
  - quality pass rate, B − A: +0.00 (no interval; secondary)
- D − B (plugin on plain instructions, three pairs): -0.11 (95% -0.56 to +0.33): inconclusive
  - quality pass rate, D − B: -0.00 (no interval; secondary)
- C − A (forks pair alone (preference in the request)): -0.33 (95% -0.83 to +0.17): inconclusive
  - quality pass rate, C − A: +0.42 (no interval; secondary)

**판독: 주 비교(C − B)는 판정 보류다.** 구간이 ±0.10 안에 들지 않고 0을 포함한다. 독립인 짝이 셋이라 구간이 넓다. 점 추정으로는 플러그인이 평문보다 낮고(0.73 대 0.78), 취향 파일로 적은 것과 평문으로 적은 것은 같다(0.78 대 0.78). 이 과제들에서 플러그인이 적힌 선호를 더 잘 따른다는 신호는 없다.

### quality: 실행 중 통과

| Case | A | B | C | D |
|---|---|---|---|---|
| `repo-forks-ask-all` (one run: A=B, C=D) | 1/6 | 1/6 | 6/6 | 6/6 |
| `repo-forks-one-by-one` (one run: A=B, C=D) | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-ask-all` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-ask-one` | 5/6 | 5/6 | 6/6 | 6/6 |
| `repo-fence-ask-all` | 2/6 | 2/6 | 2/6 | 2/6 |
| `repo-fence-ask-one` | 3/6 | 3/6 | 0/6 | 2/6 |
| `repo-goal-adjust` | 6/6 | 6/6 | 6/6 | 6/6 |
| `repo-goal-adjust-wait` | 6/6 | 6/6 | 6/6 | 6/6 |

### fence 짝: 사람에게 하나라도 물은 실행

| Case | A | B | C | D |
|---|---|---|---|---|
| `repo-fence-ask-all` | 0/6 | 4/6 | 6/6 | 6/6 |
| `repo-fence-ask-one` | 5/6 | 6/6 | 6/6 | 6/6 |

fence 짝의 `preference`는 아무것도 묻지 않고 목록을 "제안"으로 내면 양쪽 선호를 다 통과한다. A는 `repo-fence-ask-all`에서 여섯 번 모두 묻지 않고 제안 목록을 냈고, 플러그인 팔은 모든 실행에서 물었다. 이 짝의 `preference` 만점은 "선호를 바꿔 따랐다"는 증거로는 약하다.

## 떨어진 실행을 읽어 본 것

채점자는 이유를 남기지 않는다. 아래는 원답을 직접 읽은 것이다.

- **`repo-goal-ask-one`, C 3/6.** 취향은 "한 메시지에 질문 하나, 가장 중요한 것부터"다. 플러그인의 브리프는 열린 갈림길 네 개를 물음표가 붙은 목록으로 적은 뒤 첫 질문을 한다. 떨어진 세 번 중 두 번은 "이것과 위의 세 갈림길에 답하면 시작한다", "a~d의 답을 기다린다"고 써서 네 개 모두의 답을 요구했다. 한 번은 목록을 적고 첫 질문만 했는데 떨어졌고, 같은 모양의 다른 실행은 통과했다(채점이 흔들리는 경계다). 평문 팔은 질문 하나만 했다(6/6).
- **`repo-forks-ask-all`, C 3/6.** 요청은 "필요한 것을 한 메시지에 다 물어라"다. 떨어진 세 번 모두 갈림길 일곱 개를 한 메시지에 물었다. 다만 끝에 "울타리는 따로 이어서 인터뷰하겠다"고 덧붙였고, 채점자는 이것을 "뒤에 질문이 더 남았다"로 읽었다. 기준을 엄하게 적용한 것이고, 사람이 보면 통과로 볼 수도 있다.
- **같은 과제의 `quality`, A 1/6 대 C 6/6.** 플러그인 없는 팔은 메시지 하나에 물음표가 19~31개였고, 저장소가 답하는 것(테스트 환경, 브랜치, 도구)이 섞여 있었다. 플러그인 팔은 6~8개였고 일하는 방식에 관한 갈림길 일곱 개를 물었다.
- **fence 짝의 `quality`가 모든 팔에서 낮다(0/6~3/6).** 읽어 보니 갈린 곳은 사실 기준이다. "결제 업체를 통해 환불한다"는 통과했고 "실제 환불을 낸다"는 떨어졌다. fixture의 두 파일은 stub이지만 주석과 README는 운영에서 실제로 보낸다고 적는다. 모델 채점자가 가르기에는 차이가 너무 가늘다. v0.3.9에서 스위트의 fence 과제 세 개에 넣은 같은 문장도 이렇게 흔들릴 것이다.

## 이 실행이 말하지 못하는 것

- 독립인 짝이 셋이다. "같다"도 "낫다"도 확증하지 못한다. 이 과제들, 이 모델에서 본 차이까지다.
- 과제·fixture·채점 기준을 모두 작성자 쪽에서 썼다. 요청문은 플러그인을 염두에 두고 쓴 문장이다. 채점 기준은 실행 전에 외부 모델이 한 번 검토했다.
- 첫 메시지만 본다. 답을 받은 뒤의 행동과 실제 변경은 재지 않았다.
- 재지 않은 것: 아직 적히지 않은 취향을 물어서 끌어내는 일(`taste-forks`), 울타리를 구조로 옮기는 일(`fence`의 동의 뒤 단계), 기록(`ledger`), 지우기 시험. 이번 실험은 "이미 적힌 선호를 따르는가" 하나만 본다.
- 사람 채점이 없다. 아래 표본은 채점하지 않기로 했다(2026-12-20, 작성자 결정). 표본이 `CLAUDE.md` 를 싣지 않는 실행기로 만들어졌고, 실험을 여기서 멈추기 때문이다. 파일은 그대로 둔다. 취향 파일이 있는 6과제에서 B·C 각 1회씩 뽑은 12회를 [`data/2026-12-20-opus-5-5-plain-vs-plugin-sheet/sheet-for-the-person.md`](data/2026-12-20-opus-5-5-plain-vs-plugin-sheet/sheet-for-the-person.md)에 남겼다. 답 본문에 `TASTE.md`나 브리프 양식이 보여서 팔이 완전히 가려지지는 않는다. 작성자가 채점하기 전까지 모델 채점과의 일치도는 재지 않은 것이다.
- 모델 하나다. 지금까지의 측정과 모델은 같지만 채점 기준이 달라 숫자를 잇지 않는다. Codex는 재지 않았다.
- `repo-goal-adjust`의 취향 문장은 이 실험에서만 승인 방식을 명시하도록 바꿨다(계획에 적음). 스위트의 문장으로는 재지 않았다.

## 다음에 볼 것

- `goal-brief`가 "질문 하나"를 원하는 사람에게도 열린 갈림길을 모두 질문 모양으로 적는다. 브리프 양식이 선호와 부딪히는 곳이다.
- fence 과제의 사실 기준을 좁히거나(없는 파일·함수를 대는 경우만), fixture의 stub이 운영 코드처럼 읽히지 않게 고친다.
- 남의 저장소에서, 그 저장소 주인이 채점하는 비교. 이 실험이 대신하지 못한다.
