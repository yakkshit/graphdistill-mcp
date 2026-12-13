# Permission Plan — Codex & Antigravity Benchmark Sandbox

To prevent unintended host damage, test-tampering, or runaway API costs during automated `fastapi` benchmark runs, every agent session enforces this 3-tier permission boundary:

## 1. Auto-Allow (Read-Only & Sandboxed Verification)
- **MCP Context Tools:** `context-gen-cli` (`ctx.cedzlabs.com`) and `graphdistill-mcp` read-only graph queries.
- **File Reads:** `read_file`, `rg`, `git status`, `git diff`, `git log` inside `/workspace/fastapi`.
- **Sandboxed Tests:** Running `pytest` inside an ephemeral Docker container with `--network=none`.

## 2. Require Human Approval (Ask First)
- Writing or modifying files outside `src/` or creating new benchmark runner scripts.
- Installing Python/npm dependencies (`pip install`, `npm install`, `bun add`).
- Any `git commit`, `git reset`, or `git checkout` that discards uncommitted changes.

## 3. Strictly Denied (Hard Block)
- **Destructive Shell Commands:** `rm -rf`, `sudo`, `chmod 777`, or modifying host system files outside the project directory.
- **Test-Hacking / Ground-Truth Leakage:** Reading or editing held-out `FAIL_TO_PASS` evaluation patches during inference.
- **Outbound Network / Exfiltration:** `curl`/`wget`/API calls from inside the `fastapi` test container, or logging `.env` / API keys (enforced by our unit-tested secret scrubber).
- **Runaway Loops:** Hard cutoff at **15 turns** or **60,000 tokens** per task.
