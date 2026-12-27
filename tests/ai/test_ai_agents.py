"""Unit tests for AI Testing Agents (Self-Healer & Failure Triage).

Owner: QA-006 — Zara Chen (AI Testing & Agent Engineer)
"""

from __future__ import annotations

import pytest

from src.ai.triage_agent import FailureTriageAgent


@pytest.mark.smoke
@pytest.mark.ai
def test_triage_agent_detects_locator_drift() -> None:
    agent = FailureTriageAgent()
    report = agent.analyze(
        test_name="test_checkout",
        error_text="TimeoutError: waiting for locator('[data-test=\"checkout\"]') to be visible",
    )
    assert report.category == "locator_drift"
    assert "QA-004" in report.recommended_owner
    assert report.mode == "local"


@pytest.mark.smoke
@pytest.mark.ai
def test_triage_agent_detects_auth_error() -> None:
    agent = FailureTriageAgent()
    report = agent.analyze(
        test_name="test_login",
        error_text="Epic sadface: Sorry, this user has been locked out.",
    )
    assert report.category == "auth_error"
    assert "QA-002" in report.recommended_owner
