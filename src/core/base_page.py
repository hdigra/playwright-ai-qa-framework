"""BasePage abstraction wrapping Playwright Page operations.

Owner: QA-003 — Liam O'Connor (Core Base Layer Engineer)
Provides resilient waits, structured action logging, and failure artifact capture.
"""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import Locator, Page, expect

from src.config.settings import Settings, get_settings
from src.core.logger import get_logger


class BasePage:
    """Parent class for all Page Objects in the framework."""

    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        self.page = page
        self.settings = settings or get_settings()
        self.log = get_logger(self.__class__.__name__)
        self.page.set_default_timeout(self.settings.default_timeout_ms)

    def navigate(self, path: str = "/") -> None:
        """Navigate to a path relative to the configured BASE_URL."""
        base = self.settings.base_url.rstrip("/")
        url = f"{base}/{path.lstrip('/')}" if path else base
        self.log.info("navigate", url=url)
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, target: Locator | str, description: str = "") -> None:
        """Click an element after waiting for visibility."""
        locator = self._as_locator(target)
        self.log.info("click", target=description or str(target))
        locator.wait_for(state="visible")
        locator.click()

    def fill(self, target: Locator | str, value: str, *, secret: bool = False) -> None:
        """Fill an input field while redacting secret values in logs."""
        locator = self._as_locator(target)
        logged_value = "***REDACTED***" if secret else value
        self.log.info("fill", target=str(target), value=logged_value)
        locator.wait_for(state="visible")
        locator.fill(value)

    def get_text(self, target: Locator | str) -> str:
        """Return trimmed inner text for a visible element."""
        locator = self._as_locator(target)
        locator.wait_for(state="visible")
        return locator.inner_text().strip()

    def expect_visible(self, target: Locator | str) -> None:
        """Assert that an element is visible."""
        expect(self._as_locator(target)).to_be_visible()

    def expect_url_contains(self, fragment: str) -> None:
        """Assert that the current page URL contains the given fragment."""
        expect(self.page).to_have_url(f"*{fragment}*") if "*" in fragment else None
        assert fragment in self.page.url, f"Expected '{fragment}' in URL '{self.page.url}'"

    def capture_screenshot(self, name: str, directory: str = "screenshots") -> Path:
        """Save a full-page screenshot artifact and return its path."""
        out_dir = Path(directory)
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / f"{name}.png"
        self.page.screenshot(path=str(path), full_page=True)
        self.log.info("screenshot_saved", path=str(path))
        return path

    def _as_locator(self, target: Locator | str) -> Locator:
        return self.page.locator(target) if isinstance(target, str) else target
