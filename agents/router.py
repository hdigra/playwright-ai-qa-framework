"""Agent Task Router — routes new features or enhancements to the matching QA agent.

Usage:
    python -m agents.router "add self-healing locator fallback for checkout button"
    python -m agents.router --list
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

REGISTRY_PATH = Path(__file__).parent / "registry.yaml"


@dataclass(frozen=True)
class RouteResult:
    """Result of routing a task description to the QA team roster."""

    action: str  # "assign_existing" or "onboard_new_agent"
    employee_id: str | None
    name: str | None
    role: str | None
    score: int
    matched_skills: list[str]
    reason: str


def load_registry(path: Path = REGISTRY_PATH) -> dict[str, Any]:
    """Load the YAML agent registry."""
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def route_task(task_description: str, registry: dict[str, Any] | None = None) -> RouteResult:
    """Match a task description against existing agents' skills and owned paths."""
    data = registry or load_registry()
    text = task_description.lower()

    best_agent: dict[str, Any] | None = None
    best_score = 0
    best_matches: list[str] = []

    for agent in data.get("agents", []):
        matches: list[str] = []
        for skill in agent.get("skills", []):
            skill_token = skill.lower()
            pattern = r"\b" + re.escape(skill_token) + r"\b"
            alt_pattern = r"\b" + re.escape(skill_token.replace("-", " ")) + r"\b"
            if re.search(pattern, text) or re.search(alt_pattern, text):
                matches.append(skill)
        for owned in agent.get("owned_paths", []):
            clean = owned.strip("/").lower()
            if clean and clean in text:
                matches.append(f"path:{owned}")

        if len(matches) > best_score:
            best_score = len(matches)
            best_agent = agent
            best_matches = matches

    if best_agent and best_score >= 1:
        return RouteResult(
            action="assign_existing",
            employee_id=best_agent["employee_id"],
            name=best_agent["name"],
            role=best_agent["role"],
            score=best_score,
            matched_skills=best_matches,
            reason=f"Matched existing agent skills/paths: {', '.join(best_matches)}",
        )

    next_num = len(data.get("agents", [])) + 1
    suggested_id = f"QA-{next_num:03d}"
    return RouteResult(
        action="onboard_new_agent",
        employee_id=suggested_id,
        name="TBD",
        role="New Specialist Agent",
        score=0,
        matched_skills=[],
        reason="No existing agent matched this feature domain; onboard a new agent in registry.yaml.",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Route a QA task to the right agent.")
    parser.add_argument("task", nargs="?", help="Task or feature description to route.")
    parser.add_argument("--list", action="store_true", help="List all registered QA agents.")
    args = parser.parse_args()

    registry = load_registry()
    if args.list:
        for agent in registry.get("agents", []):
            print(
                f"{agent['employee_id']} | {agent['name']} | {agent['role']} "
                f"| Paths: {', '.join(agent['owned_paths'])}"
            )
        return

    if not args.task:
        parser.error("Provide a task description or use --list.")

    result = route_task(args.task, registry)
    print(f"Action: {result.action}")
    print(f"Agent : {result.employee_id} - {result.name} ({result.role})")
    print(f"Reason: {result.reason}")


if __name__ == "__main__":
    main()
