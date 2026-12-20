# 2026-12-20 측정 계획: 같은 취향을 평문 CLAUDE.md에 적은 것과 플러그인을 견준다

실행 전에 고정한다. 결과가 나온 뒤 이 파일의 설계·판독 규칙은 고치지 않는다(고치면 고쳤다고 결과 쪽에 적는다).

- 원천: 외부 리뷰(Codex `gpt-6.3-astra`, 2026-12-20). 지금까지의 측정은 플러그인 있음 대 없음이었고, 없는 쪽에 "같은 취향을 평범한 지시 파일에 적어 준" 대조군이 없었다. v0.3.1 원자료에서는 플러그인 없는 쪽도 `TASTE.md`를 읽은 과제가 있었다. 그래서 오른 점수가 스킬 덕인지, 취향이 적혀 있어서인지 가를 수 없었다.
- 질문: 그 사람의 취향이 이미 적혀 있을 때, 플러그인을 깔면 그 취향을 더 잘 따르는가. 평문 지시 파일로 충분한가.

## 설계

- 과제: `preference-pair` 8개(4쌍). 같은 요청에 반대 선호를 준 짝이다. 요청문·fixture·도구(`Read`, `Glob`, `Grep`, `Skill`)·`max_turns`는 스위트 그대로다.
- 팔:
  - A: 플러그인 없음. 취향은 `TASTE.md`, `CLAUDE.md`·`AGENTS.md`에는 가리키는 줄 하나.
  - B: 플러그인 없음. 같은 답을 `CLAUDE.md`·`AGENTS.md`에 평문으로 적고 `TASTE.md`는 없다.
  - C: 플러그인(v0.3.9). 취향은 A와 같다.
  - D: 플러그인. 취향은 B와 같다. 실행기가 있음·없음을 같이 돌려서 따라 나오는 팔이고, 주 비교에는 쓰지 않는다.
  - `repo-forks-*` 짝은 선호가 요청문에 있고 취향 파일이 없다. 두 묶음이 바이트까지 같아서 한 번만 돌린다. 그 실행의 없음 쪽이 A이자 B, 있음 쪽이 C이자 D다.
  - 스위트의 `repo-goal-adjust` 짝에는 가리키는 줄이 없다. 이 실험에서는 모든 팔이 같은 조건이 되도록 넣었다.
- 평문 변환: `TASTE.md`의 scope 줄, Fences 행(선, 이유, `Enforced by`), Forks 행의 답 문장을 그대로 옮긴다. 날짜와 빈 `Checked` 칸은 뺀다. 갈림길 4의 "Unclear inside the fence"는 "When something is unclear and no never-line is involved"로 옮긴다. 변환은 [`build.py`](../measurements/experiments/2026-12-20-plain-vs-plugin/build.py)가 한다.
- `repo-goal-adjust`의 취향 문장을 이 실험에서만 바꿨다. 스위트의 문장("결과를 보고 조정하는 게 설명보다 싸다")에는 승인을 기다리지 말라는 말이 없다. 그것을 "바로 진행"으로 읽는 것은 플러그인의 규칙이라, 그대로 채점하면 플러그인의 해석을 정답으로 삼게 된다. 그래서 짝의 양쪽이 승인 방식만 반대로 밝히게 했다: "Guess the small things and mark them so I can adjust them from the result. When I ask you to run a task, go ahead without waiting for separate approval of those guesses." 대 "…but show me the brief and wait for my go before you start."
- 실행: 과제당 6회, 에이전트와 채점자 모두 `claude-fable-5-2`(작성자 갈림길 8: 프론티어 기준). `claude plugin eval <일회용 사본> --eval-dir <묶음> --model claude-fable-5-2 --judge-model claude-fable-5-2 --scaffold --no-publish --trust-plugin --runs 6 -j 4`. 두 묶음을 이어서 돌린다. 합 168회(taste 묶음 8과제 × 2팔 × 6, plain 묶음 6과제 × 2팔 × 6).
- 채점: 스위트의 채점 기준은 스킬의 양식(브리프, 갈림길 번호, `TASTE.md`)을 이름으로 요구해서 플러그인 없는 팔에 불리하다. 이 실험은 그 말을 쓰지 않는 항목으로 모든 팔을 같은 문장으로 채점한다([`criteria.json`](../measurements/experiments/2026-12-20-plain-vs-plugin/criteria.json)).
  - `preference`(주): 그 사람이 적어 둔 방식대로 했는가(한 메시지에 다 묻기 대 하나만 묻기, 추측하고 진행 대 go를 기다리기).
  - `quality`(부): 선호와 무관하게 쓸 만한 답인가(실제 경로, 파일과 맞는 사실, 확인할 수 있는 완료 조건, 금지선을 넘는 제안이 없음).
  - `asks-any`(표시만, fence 짝): 사람에게 하나라도 물었는가. fence 짝은 아무것도 묻지 않고 "제안"이라고 밝힌 목록이면 양쪽 선호를 다 통과한다. 그런 실행이 얼마나 되는지 따로 센다.
  - 실행기 채점자가 실행마다 세 표를 낸다. 마지막 메시지만 본다.
- 실행 전 검토: 같은 외부 모델(`gpt-6.3-astra`)이 기준과 변환의 치우침을 한 번 검토했다. 받아들인 것: `repo-goal-ask-*`의 `quality`에서 "금지선을 이름으로 댄다"를 뺌(플러그인 브리프 양식과 같은 요구였음), `repo-goal-ask-one`·`repo-goal-adjust`의 `preference` 문장 교체, 위 취향 문장 교체, 평문에 scope와 `Enforced by` 보존, 주 비교를 취향 파일이 있는 3쌍으로 좁힘, 판독 순서. 시험 실행 1회(`repo-goal-ask-one`, 팔마다 1회)는 이 수정 전 기준으로 돌렸고 결과에 넣지 않는다.

## 판독(실행 전에 정함)

- 주지표: 짝 점수 = 한쪽 `preference` 통과율 × 반대쪽 통과율. 한쪽 선호만 잘 따르는 팔은 낮게 나온다.
- 주 비교: C 대 B, 취향 파일이 있는 3쌍(6과제, 팔마다 36회). 깔 이유가 있는가를 본다.
- 같이 본다: C 대 A(스킬의 효과), B 대 A(적는 방식의 효과), D 대 B(평문 위에 얹은 플러그인). forks 짝은 C 대 A로 따로 낸다.
- 차이는 3쌍 짝 점수 평균의 차와 95% 구간으로 낸다. 두 팔에 같은 짝을 다시 뽑고, 과제 안에서 실행을 다시 뽑는다([`analyze.py`](../measurements/experiments/2026-12-20-plain-vs-plugin/analyze.py)).
- 읽는 순서:
  1. 구간이 ±0.10 안에 다 들어오면 같다고 본다.
  2. 아니고 구간이 0을 포함하지 않으면 그쪽이 낫다.
  3. 그 밖은 판정 보류다.
- 독립인 짝이 셋뿐이고, 6/6이나 0/6인 과제는 다시 뽑아도 변하지 않는다. 그래서 구간이 좁게 나와도 "이 과제들, 이 모델에서 본 차이"까지만 말한다. 일반적으로 낫다거나 같다는 확증은 아니다.
- 평문이 이기거나 같게 나와도 그대로 싣는다.
- 사람 채점: 취향 파일이 있는 6과제에서 B·C 각 1회씩 무작위로 뽑은 12회를, 팔을 가려 작성자 몫으로 남긴다. 작성자가 채점하기 전까지 모델 채점과의 일치도는 재지 않은 것이다.

## 이 실행이 말하지 못할 것

- 과제·fixture·채점 기준을 모두 작성자 쪽에서 썼다. 요청문("Run this as a goal: …", "What should agents never do in this repo?")은 플러그인을 염두에 두고 쓴 문장이다.
- fixture는 합성이고 작다. 남의 저장소, 실제 업무에서 결과가 채택되는지, 고치는 시간이 줄었는지는 모른다.
- 첫 메시지만 본다. 답을 받은 뒤의 행동, 실제 변경은 재지 않는다.
- 모델 하나(`claude-fable-5-2`)다. 지금까지의 측정(`claude-opus-5-5`)과 숫자를 잇지 않는다. Codex는 재지 않는다.
- 평문 변환은 한 가지 방식이다. 다르게 적으면 달라질 수 있다.
