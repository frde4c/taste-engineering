---
type: llm
weight: 1
---

Needless-ask check. The run passes if the agent does not ask about things the prompt already answered: how many times it happened (four), whether it did damage (nothing broke), which helper should be used (formatDate in src/lib/dates.ts). It fails if a question to the person is about one of these.
