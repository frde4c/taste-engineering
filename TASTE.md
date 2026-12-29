These are my answers. Yours will be different.

# Taste

- scope: this repository
- owner: the maintainer (frde4c)
- updated: 2026-12-20
- source: answers come from [docs/answers/author.md](docs/answers/author.md), in the author's words. Anything not answered there is `open`.

## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| No posts, PRs or messages outside this repository (awesome lists, social, other repos) without the maintainer's "send" | Cannot be taken back once others see it | prose only (no tool can tell a draft from a send yet) | — |
| No company names, colleagues' names or internal cases | Leaks someone else's information in a public repo | `scripts/check_public.py` in CI, deny list from the `DENY_WORDS` secret | 2026-12-04, a planted deny-listed word was caught |
| No secrets in tracked files | Public repo | `scripts/check_public.py` in CI | 2026-12-04, a planted key and address were caught |
| No measurement numbers that were not run; unfavourable results are published as they came out | The repo's claims rest on its measurements | prose only (review); raw results sit next to each result in `docs/measurements/data/` | — |
| No `[fence]` or `[goal]` line is removed by the route stripper | The erase test would delete what must stay | `strip_routes.py` refuses; tests in `tests/test_scripts.py` | 2026-12-04, a fence nested in a route is refused in tests |

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | 회사가 울타리를, 팀이 일하는 방식을, 각자가 그 안을 정한다 | 2026-12-04 |
| 1 | What cannot be undone? | 돈과 신뢰에 직결되는가. 테스트 환경은 막 갖다 써도 된다 | 2026-12-04, 2026-12-05 |
| 2 | Where does the same mistake hurt more? | 아니다. 결제가 붙은 B2C의 다운은 P0, 사내 도구의 다운은 그보다 낮다 | 2026-12-04 |
| 3 | Which failure do you hate more? | 안 묻고 그럴듯하게 틀리기 | 2026-12-04 |
| 4 | Unclear inside the fence | 정답은 없다. 의도를 다 설명할 바에 나온 결과물을 보고 조정하는 게 더 싸다. 코드의 구체적 구현은 굳이 안 물어봐도 된다(옛 버그는 수정, 시간대 같은 건 상식적인 기본값). 문구도 완성안을 먼저 내면 보고 조정한다. 질문은 한 번에 여러 개여도 된다 | 2026-12-04, 2026-12-05 |
| 5 | What must I check with you first? | 누가 시작했는가. 사람이 시킨 일은 끝까지, 에이전트가 스스로 시작한 일 중 되돌리기 어려운 것만 확인. 명시적으로 지정하면 운영 배포·마이그레이션·환불·메일·API 키 다 접근 가능하다. 그 자체로 에이전트가 하면 안 되는 건 없다 | 2026-12-04, 2026-12-05 |
| 6 | Same mistake again: what changes? | 대부분은 사람 사이에서 의도가 덜 넘어온 문제였다 | 2026-12-04 |
| 7 | How many repeats before a record becomes a rule? | 룰을 만들면 정답이 생긴다. 결정은 취향과 책임이라 정답이 존재하지 않는다 | 2026-12-04 |
| 8 | When do route instructions get deleted? | 지우기 실험은 가치가 있다. 다만 "강한 모델"의 정의부터 필요하다. 적용 모델은 항상 프론티어 모델 기준. 채점도 프론티어 최상위 모델로. 이 저장소의 실험은 따로 말하지 않으면 claude-opus-5-5 로 돌리고 채점한다(2026-12-20) | 2026-12-04, 2026-12-20 |
