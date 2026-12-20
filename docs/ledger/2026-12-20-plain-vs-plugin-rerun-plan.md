# 2026-12-20 재실행 계획: 평문 CLAUDE.md 대 플러그인, `CLAUDE.md` 가 실리는 조건에서

실행 전에 고정한다. [인터뷰 측정 계획](2026-12-20-interview-plan.md)의 「바뀐 것」에 적은 발견 때문에 다시 돌린다.

## 왜

- [첫 실행](../measurements/2026-12-20-opus-5-5-plain-vs-plugin.md)은 `claude plugin eval` 로 돌았다. 그 실행기의 임시 폴더는 신뢰 승인이 없어서 Claude Code 가 저장소의 `CLAUDE.md` 를 문맥에 싣지 않는다. 네 조건 모두 에이전트가 지시 파일을 직접 열어 봤을 때만 그 내용을 알았다.
- 사람의 저장소에서는 `CLAUDE.md` 가 늘 실린다. README 의 「평문으로 적어도 똑같이 잘 따른다」는 문장은 그 조건에서 잰 적이 없다.

## 무엇을 그대로 두나

- 과제 8개(반대 선호 짝 4쌍), 채점 기준([`criteria.json`](../measurements/experiments/2026-12-20-plain-vs-plugin/criteria.json)), 조건 넷(A 플러그인 없음 + `TASTE.md`, B 플러그인 없음 + 평문 `CLAUDE.md`, C 플러그인 + `TASTE.md`, D 플러그인 + 평문), 과제당 6회, 모델(`claude-opus-5-5` 실행·채점), 플러그인 v0.3.9.
- 지표(취향 파일이 있는 세 쌍의 짝 점수), 주 비교(C − B), 판독 규칙(±0.10 안이면 같다, 0 을 포함하지 않으면 그쪽이 낫다, 그 밖은 판정 보류), 분석 스크립트(첫 실행의 `analyze.py`).

## 무엇이 다른가

- 실행기: [`tasks.py`](../measurements/experiments/2026-12-20-interview/tasks.py). 신뢰된 폴더 아래의 작업 폴더에서 돌려 `CLAUDE.md` 가 실린다. 묶음은 [`rerun_plain_vs_plugin.py`](../measurements/experiments/2026-12-20-interview/rerun_plain_vs_plugin.py)가 첫 실행의 `build.py` 로 그대로 만든다.
- 채점자: 같은 모델, 같은 기준이지만 채점 지시문은 `tasks.py` 의 것이다(요청·기준·마지막 답을 주고 3표 중 2표). 평가 실행기의 채점 지시문은 공개돼 있지 않아 똑같이 맞출 수 없다. 그래서 첫 실행과 숫자를 일대일로 견주지 않고, 이번 실행 안의 조건끼리만 견준다.

## 실행 전에 본 것

- 첫 실행의 결과 전부.
- 인터뷰 측정의 선별 결과(평문으로 적은 선호의 통과가 48회 중 23회에서 42회로 오름). 이 재실행의 과제로 돌려 본 것은 없다.

## 상한

- 168회, 예상 $35, 상한 $60(묶음마다 $30).

## 결과

[`docs/measurements/2026-12-20-opus-5-5-plain-vs-plugin-rerun.md`](../measurements/2026-12-20-opus-5-5-plain-vs-plugin-rerun.md). 168회, 오류 0, $29.73. 주 비교 C − B 는 +0.17(95% −0.33 ~ +0.67)로 판정 보류다. 떨어진 답 네 개의 이유를 같은 채점 지시문으로 한 번씩 다시 물은 것은 결과가 나온 뒤에 한 진단이고 결과에 넣지 않았다.
