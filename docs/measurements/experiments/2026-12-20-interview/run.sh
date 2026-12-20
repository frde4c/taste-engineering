#!/bin/bash
# The whole run, in order. Usage: run.sh <step> <work dir> <repository root>
#   steps: screen | interviews | tasks | recall
# <work dir> gets: root/ (a plain directory, so its suites run with no plugin), plugin/ (a throwaway copy of
# the plugin at the version under test), interviews/, and the result JSON of each step.
set -euo pipefail
STEP="$1"; W="$2"; REPO="$3"
E="$REPO/docs/measurements/experiments/2026-12-20-interview"
mkdir -p "$W/root"
if [ ! -d "$W/plugin" ]; then cp -R "$REPO/plugins/taste-engineering" "$W/plugin"; rm -rf "$W/plugin/evals/results"; fi
# working copies are made here: below a trusted directory, so Claude Code loads the project's CLAUDE.md (see tasks.py)
BASE="${BASE:-$HOME/.cache/te-interview-exp}"

case "$STEP" in
  screen)
    python3 "$E/build.py" screen "$W/root" "$W/plugin"
    python3 "$E/tasks.py" "$W/root/evals-screen" "$W/screen.json" --base "$BASE" -j 6 --max-cost 30
    python3 "$E/analyze.py" screen "$W/screen.json" "$E/selected.json"
    ;;
  interviews)
    # 2 arms x 3 repetitions x 2 profiles, four at a time. An interview that ends with an error is run once more.
    one() {
      arm="$1"; profile="$2"; rep="$3"
      args=(--arm "$arm" --profile "$profile" --rep "$rep" --dims "$E/selected.json" --fixture "$W/plugin/evals/_fixtures/shop" --out "$W/interviews" --base "$BASE")
      if [ "$arm" = P ]; then args+=(--plugin "$W/plugin"); fi
      python3 "$E/interview.py" "${args[@]}" || python3 "$E/interview.py" "${args[@]}" || true
    }
    export -f one; export E W BASE
    for rep in 1 2 3; do for profile in 1 2; do for arm in P B; do echo "$arm $profile $rep"; done; done; done \
      | xargs -P 4 -L 1 bash -c 'one $0 $1 $2'
    ;;
  tasks)
    python3 "$E/build.py" final "$W/root" "$W/plugin" "$E/selected.json" "$W/interviews"
    # the two suites run side by side, so a stop on cost cuts every condition alike
    python3 "$E/tasks.py" "$W/root/evals-final" "$W/final-plain.json" --base "$BASE" -j 4 --max-cost 45 &
    python3 "$E/tasks.py" "$W/plugin/evals-final-p" "$W/final-plugin.json" --base "$BASE" --plugin "$W/plugin" -j 4 --max-cost 35 &
    wait
    ;;
  recall)
    python3 "$E/recall.py" "$W/interviews" "$W/recall.json"
    python3 "$E/analyze.py" final "$W/final-plain.json" "$W/final-plugin.json" "$E/selected.json" "$W/interviews" "$W/recall.json"
    ;;
  *) echo "unknown step: $STEP" >&2; exit 2 ;;
esac
