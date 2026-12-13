# M1 Specification: GraphDistill-MCP (Asodi, Dasari)

**Course:** Agentic Coding — AI-Assisted Programming with LLMs (WS 2026/27)  
**Milestone:** M1 — Spec, Setup, Permission Plan & Checkpoint 1  
**Baseline Tool:** `context-gen-cli` ([ctx.cedzlabs.com](https://ctx.cedzlabs.com/) / `github.com/yakkshit/context-gen-cli`)  
**Coding Agents Used:** Codex & Antigravity

---

## 1. Scoped Benchmark (Addressing M0 Feedback #1)
- **Target Repository:** **`fastapi/fastapi`** (single repository to start; ~100k LOC Python, mature pytest suite).
  - *Stretch goal (only if `fastapi` completes ahead of schedule):* add 1 second Python repo (`pydantic` or `httpx`).
  - *Removed from scope:* Mutation testing (out of scope for one term).
- **Task Count:** **15 tasks** (middle of the suggested 10–20 range).

---

## 2. Exact Definition of a "Task" & "Done" (Addressing M0 Feedback #2)
- **Task Source:** 15 real closed GitHub issues/PRs from `fastapi/fastapi` (drawn from SWE-bench / `fastapi` git history), each packaged with:
  1. `base_commit`: exact pre-fix git SHA,
  2. `issue_prompt`: original GitHub issue text,
  3. `test_patch`: ground-truth `FAIL_TO_PASS` + `PASS_TO_PASS` pytest cases.
- **What the Agent Receives:**
  - `issue_prompt` + checked-out `fastapi` repo at `base_commit` + MCP context via either:
    - **Condition A (Baseline):** `context-gen-cli` (AST + ignore-filtered full context)
    - **Condition B (Treatment):** `GraphDistill-MCP` (query-conditioned dependency subgraph pruning)
  - Hard per-task cap: **max 15 tool turns** / **max 60,000 input+output tokens**.
- **Definition of "Done" (`Pass@1`):**
  - A task is marked **PASS** if and only if applying the agent's generated `git diff` inside an isolated Docker container makes **100% of `FAIL_TO_PASS` and `PASS_TO_PASS` pytest cases pass** with exit code `0`.
- **Primary Metrics:**
  1. `Pass@1` (%)
  2. Total tokens consumed per task (`input + output`)
  3. Tokens per solved task & wall-clock time (seconds)

---

## 3. Patch Quality Proxy (Addressing M0 Feedback #3)
- External maintainer recruitment is dropped.
- **Proxy:** **Blind paired review** by the authors on anonymized diffs (Condition A vs. Condition B, randomized order) scored 1–3 on:
  1. Minimal diff scope (no unrelated edits),
  2. Idiomatic FastAPI style,
  3. No test-bypassing workarounds.

---

## 4. Single Main Contribution & Secret Scrubbing (Addressing M0 Feedback #4)
- **Primary Research Contribution:** Reducing total context tokens at equal (or higher) `Pass@1` using graph-distilled MCP retrieval (`GraphDistill-MCP` vs. `context-gen-cli`).
- **Secret Scrubbing:** Scoped strictly as a **standalone, unit-tested regex + Shannon-entropy pre-filter** verified against a synthetic seeded-secret test fixture (`pytest tests/test_secret_scrubber.py`), not a separate research claim.

---

## 5. Compute & API Budget (Addressing M0 Feedback #5)
- **Run Matrix:** `15 tasks × 2 conditions (Baseline + GraphDistill-MCP) × 1 Pass@1 run = 30 primary runs` (plus up to 30 second-pass runs for variance = **60 runs max**).
- **Model:** Low-cost coding model (e.g., `gpt-4o-mini` / `gemini-2.5-flash` / Codex CLI quota).
- **Per-Run Token Cap:** `60,000` tokens max.
- **Total Budget Cap:** **≤ $20.00 USD total** across M1 + M2 (`60 runs × ~$0.05–$0.25/run`). Early-abort any run exceeding the 15-turn or 60k-token cap.

---

## 6. Pair Contribution Log (M1)
| Member | Assigned M1 Responsibilities |
| :--- | :--- |
| **Venkata Sai Yakkshit Reddy Asodi** | Revised `M1_SPEC.md` (`fastapi` 15-task scope & budget), `AGENTS.md` + `.mcp.json` setup, `PERMISSION_PLAN.md`, `tests/test_secret_scrubber.py` |
| **Dasari** | Curate & verify the 15 `fastapi` task entries in `tasks.json` (issue prompt + base commit + test target), run 1 Codex/Antigravity baseline pass, and add inline annotations to `CHECKPOINT_1_TRANSCRIPT.md` |
