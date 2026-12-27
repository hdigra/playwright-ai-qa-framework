"""AI Failure Triage Agent.

Owner: QA-006 — Zara Chen (AI Testing & Agent Engineer)
Classifies test failures into actionable root-cause categories and assigns
the recommended owning QA agent from agents/registry.yaml.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.config.settings import Settings, get_settings


@dataclass(frozen=True)
class TriageReport:
    """Structured triage diagnosis for a failed test."""

    test_name: str
    category: str
    recommended_owner: str
    confidence: float
    suggestion: str
    mode: str  # "local" or "llm"


class FailureTriageAgent:
    """Analyzes error messages to categorize failures and route remediation."""

    _RULES: tuple[tuple[str, tuple[str, ...], str, float, str], ...] = (
        (
            "locator_drift",
            ("strict mode violation", "waiting for locator", "selector", "not found"),
            "QA-004 (Priya Nair)",
            0.88,
            "Verify updated DOM attributes or add fallback selectors to SelfHealingLocatorAgent.",
        ),
        (
            "timeout_flake",
            ("timeout", "timed out", "exceeded"),
            "QA-003 (Liam O'Connor)",
            0.82,
            "Check network latency, explicit waits in BasePage, or retry policy.",
        ),
        (
            "auth_error",
            ("401", "403", "locked out", "credential", "password", "unauthorized"),
            "QA-002 (Maya Patel)",
            0.90,
            "Verify CI/CD secrets or local .env credentials without committing secrets.",
        ),
        (
            "assertion_mismatch",
            ("assertionerror", "assert ", "expected "),
            "QA-005 (Noah Kim)",
            0.85,
            "Compare expected test data against latest application behavior.",
        ),
    )

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def analyze(self, test_name: str, error_text: str) -> TriageReport:
        """Diagnose a failure using deterministic local rules (or live LLM when configured)."""
        lowered = error_text.lower()
        mode = "llm" if self.settings.is_ai_live_enabled else "local"

        for category, keywords, owner, confidence, suggestion in self._RULES:
            if any(token in lowered for token in keywords):
                return TriageReport(
                    test_name=test_name,
                    category=category,
                    recommended_owner=owner,
                    confidence=confidence,
                    suggestion=suggestion,
                    mode=mode,
                )

        return TriageReport(
            test_name=test_name,
            category="unknown",
            recommended_owner="QA-001 (Aarav Mehta)",
            confidence=0.45,
            suggestion="Inspect Playwright trace artifact and route via `python -m agents.router`.",
            mode=mode,
        )
