# CLAUDE.md

## Project: triage-service
A deployed AI service built to a basic production standard. An alert
arrives over HTTP, and an agent investigates it with tools served over MCP:
six confusable read tools plus a dry-run `post_incident_comment`. It returns
a structured summary. The stack is FastAPI, Postgres with pgvector, a seeded
synthetic telemetry "world", Docker, CI/CD, Prometheus/Grafana and kind.
It produces task files in toolprobe's format and installs a pinned toolprobe
release as its CI gate.

## Hard rules
- Each eval task is DIFFERENT, and evals run at temperature 0.
- Shuffle tool order on every trial. Record the order shown.
- Ground truth comes from the verifier, never from judgment.
- Wilson interval, never the normal approximation. n beside every rate.
- Report per model. Never average across models. Pin exact snapshots.
- The agent never remediates. Its only write tool is dry-run and allowlisted.

## Before each phase
State a plan in 10 lines or fewer: files, purpose, assumptions, and
the 2-3 decisions I might regret. Wait for approval.
Planning is done: the build plan is the plan. Skip brainstorming and
do not re-plan the project.
Red-zone code (verifier, idempotency, restart recovery): a check written
first, then code.
A phase is done only when its "Done when" check passes and a review
agent has read the diff.

## Authorship
- Author in pyproject, LICENSE and README: Abhinav Sahu.
- Commit messages carry no Co-Authored-By trailer.

---

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.
