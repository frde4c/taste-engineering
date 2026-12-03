---
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Run as a goal: rename the REST endpoint /api/v1/userInfo to /api/v1/users/me across our backend and the web client in this monorepo, update tests, and make CI green. Old mobile app versions in the store still call /api/v1/userInfo.
