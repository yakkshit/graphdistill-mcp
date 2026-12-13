# GraphDistill-MCP (M1 Setup)

Token-efficient, query-conditioned MCP context pruning will be evaluated against `context-gen-cli` on 15 `fastapi/fastapi` tasks.

## Verified CLI & MCP Versions
- **Python:** `3.11.5`
- **pytest:** `9.0.3`
- **Node.js:** `v22.15.0`
- **Bun:** `1.4.2`
- **Baseline MCP Server (`context-gen-cli`):** `1.3.9` (`https://ctx.cedzlabs.com/`)

## From Clean Clone to First Agent Run
```bash
# 1. Clone repo and enter project directory
git clone <YOUR_REPO_URL> && cd <REPO_DIR>

# 2. Install the pre-commit secret-check hook
cp hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit

# 3. Verify the M1 thin slice (harness + seeded-secret unit tests)
python3 benchmark_runner.py
python3 -m pytest -v

# 4. Verify baseline MCP server CLI is runnable
npx -y context-gen-cli@1.3.9 --version

# 5. Start your coding agent (Codex or Antigravity) using AGENTS.md + .mcp.json
#    Make sure PERMISSION_PLAN.md rules are active, then export raw logs to transcripts/
```

## Repository Contents
- `SPEC.md` — Acceptance criteria, 5 edge cases, out-of-scope, 4 slices
- `M1.md` — Attacker view, M2 baseline and budget, thin-slice Rung 4 check, disclosures
- `AGENTS.md` & `.mcp.json` — Agent instructions & MCP server wiring
- `PERMISSION_PLAN.md` — Allow / Ask / Deny rules with reasons
- `hooks/pre-commit` — Automated secret-leakage check before git commits
- `tasks.json` — 15 `fastapi/fastapi` benchmark tasks
- `benchmark_runner.py` & `tests/test_secret_scrubber.py` — Executable thin slice
- `transcripts/` — Raw agent session exports
