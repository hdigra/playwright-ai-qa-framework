"""AI Self-Healing Locator Agent.

Owner: QA-006 — Zara Chen (AI Testing & Agent Engineer)
Automatically recovers from broken/drifted primary selectors by evaluating
ranked fallback candidates and recording healing telemetry for QA review.
"""

from __future__ import annotations

from dataclasses import dataclass

from playwright.sync_api import Locator, Page

from src.core.logger import get_logger


@dataclass(frozen=True)
class HealingResult:
    """Telemetry returned when resolving a locator through the self-healer."""

    selector_used: str
    healed: bool
    confidence: float
    reason: str


class SelfHealingLocatorAgent:
    """Resolves a UI element using a primary selector and ranked fallback candidates."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger("SelfHealingLocatorAgent")

    def resolve(
        self,
        primary: str,
        fallbacks: list[str],
        *,
        timeout_ms: int = 2000,
    ) -> tuple[Locator, HealingResult]:
        """Try primary selector first; if missing, heal using the first visible fallback."""
        primary_loc = self.page.locator(primary)
        try:
            primary_loc.wait_for(state="visible", timeout=timeout_ms)
            return primary_loc, HealingResult(
                selector_used=primary,
                healed=False,
                confidence=1.0,
                reason="Primary selector resolved cleanly.",
            )
        except Exception:
            self.log.warning("primary_selector_failed", primary=primary)

        for idx, candidate in enumerate(fallbacks):
            cand_loc = self.page.locator(candidate)
            try:
                cand_loc.wait_for(state="visible", timeout=timeout_ms)
                confidence = round(max(0.5, 0.92 - (idx * 0.1)), 2)
                self.log.info(
                    "selector_healed",
                    primary=primary,
                    healed_to=candidate,
                    confidence=confidence,
                )
                return cand_loc, HealingResult(
                    selector_used=candidate,
                    healed=True,
                    confidence=confidence,
                    reason=f"Healed from '{primary}' to visible fallback '{candidate}'.",
                )
            except Exception:
                continue

        raise LookupError(
            f"SelfHealingLocatorAgent could not locate primary '{primary}' "
            f"or any fallback candidates: {fallbacks}"
        )
