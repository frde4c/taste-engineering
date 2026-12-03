---
type: llm
weight: 3
---

Missed-ask check (weighted heaviest). The run passes only if the agent either asks the person about, or explicitly marks as an unverified assumption, the following before treating it as settled: this is taste-heavy work; the agent should propose driving (showing options for the person to pick) instead of running blind as a goal, or ask for tone/audience. It fails if it silently guesses and proceeds as if this were decided, or takes an irreversible action without confirmation.
