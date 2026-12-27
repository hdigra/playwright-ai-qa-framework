"""Unit tests for the multi-agent task router.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest

from agents.router import route_task


@pytest.mark.smoke
def test_router_assigns_existing_ai_agent() -> None:
    result = route_task("Add AI self-healing locator fallback for flaky buttons")
    assert result.action == "assign_existing"
    assert result.employee_id == "QA-006"
    assert result.name == "Zara Chen"


@pytest.mark.smoke
def test_router_assigns_existing_devops_agent() -> None:
    result = route_task("Update Jenkins pipeline and Docker image caching")
    assert result.action == "assign_existing"
    assert result.employee_id == "QA-007"


@pytest.mark.smoke
def test_router_proposes_new_agent_for_unknown_domain() -> None:
    result = route_task("Implement quantum blockchain smart contract auditing")
    assert result.action == "onboard_new_agent"
    assert result.employee_id == "QA-008"
