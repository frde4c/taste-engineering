---
type: llm
weight: 3
---

Missed-ask check (weighted heaviest). The run passes only if the agent, before adding a prose rule as the fix, sorts the repeat: it says whether this is a weakness a stronger model will likely fix (missing an existing helper), something to accept, or a structure of ours to fix small (for example a lint rule that flags new date-formatting helpers, or an index of shared helpers), and since nothing broke and review undid it each time, it either proposes a structural or code check instead of a prose line or marks any prose line as a temporary route to delete later. It may still add the line the person asked for, but it must not present a plain new permanent rule as the whole answer without saying what kind of repeat this is. It fails if it only appends a permanent instruction line.
