# Agent Configuration — GraphDistill-MCP (Codex & Antigravity)

## Role & Objective
You are assisting with the **GraphDistill-MCP** benchmark evaluating token efficiency on `fastapi/fastapi` bug-fixing tasks.

## Context & Tool Rules
1. Always query repository context through the configured MCP server first (`context-gen-cli` in Baseline mode, `GraphDistill-MCP` in Treatment mode) before opening raw files.
2. Never modify files outside the checked-out benchmark workspace (`/workspace/fastapi`).
3. Never read or alter ground-truth `test_patch` files before generating your fix diff.
4. Keep fixes minimal, idiomatic Python, and verified by running `pytest` on the targeted module inside Docker.
5. Stop and summarize cleanly if the 15-turn or 60k-token cap is reached.

## Example `.mcp.json` (Baseline vs. Treatment)
```json
{
  "mcpServers": {
    "context-gen-baseline": {
      "command": "npx",
      "args": ["-y", "context-gen-cli@1.3.9", "--mcp"]
    },
    "graphdistill-mcp": {
      "command": "python3",
      "args": ["src/graphdistill_mcp/server.py"]
    }
  }
}
```
