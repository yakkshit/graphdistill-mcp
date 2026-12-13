"""Minimal M1 Benchmark Harness Skeleton for GraphDistill-MCP."""

import json
from pathlib import Path
from tests.test_secret_scrubber import scrub_secrets


def load_benchmark(path: str = "tasks.json") -> dict:
    """Load and validate the M1 task configuration."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    assert data["repository"] == "fastapi/fastapi"
    assert len(data["tasks"]) == 15, f"Expected 15 tasks, got {len(data['tasks'])}"
    assert data["max_tokens_per_task"] <= 60000
    assert data["budget_cap_usd"] <= 20.0
    return data


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    config = load_benchmark(str(base_dir / "tasks.json"))
    sample_prompt = scrub_secrets(
        f"Repo: {config['repository']} | Tasks: {len(config['tasks'])} | Cap: {config['max_tokens_per_task']} tokens"
    )
    print("M1 HARNESS READY:", sample_prompt)


if __name__ == "__main__":
    main()
