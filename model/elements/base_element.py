from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from playwright.sync_api import Locator, Page, expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class BaseElement:
    """Lightweight wrapper around a Playwright Locator.

    Supports both accessible Playwright Locators (e.g., get_by_role, get_by_label)
    and string-based CSS/XPath selectors (including dynamic .format() templates).
    """

    def __init__(self, page: Page, selector: str | Locator) -> None:
        self.page = page
        self._raw_selector = selector
        self.selector_repr = selector if isinstance(selector, str) else repr(selector)
        self.locator: Locator = page.locator(selector) if isinstance(selector, str) else selector

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(selector={self.selector_repr!r})"

    def __iter__(self) -> Iterator[Locator]:
        return iter(self.locator.all())

    def __getitem__(self, index: int) -> Locator:
        return self.locator.nth(index)

    def __len__(self) -> int:
        return self.locator.count()

    @property
    def element(self) -> Locator:
        return self.locator.first

    @property
    def elements(self) -> list[Locator]:
        return self.locator.all()

    def click(self, **kwargs) -> None:
        self.element.click(**kwargs)

    def is_enabled(self) -> bool:
        return self.element.is_enabled()

    def wait_for_visible(self, timeout: float = 5000) -> Locator:
        self.element.wait_for(state="visible", timeout=timeout)
        return self.element

    def wait_for_clickability(self, timeout: float = 5000) -> Locator:
        self.wait_for_visible(timeout=timeout)
        expect(self.element).to_be_enabled(timeout=timeout)
        return self.element

    def is_clickable(self, timeout: float = 5000) -> bool:
        try:
            self.wait_for_clickability(timeout=timeout)
            return True
        except (AssertionError, PlaywrightTimeoutError):
            return False

    def is_visible(self, timeout: float = 5000) -> bool:
        try:
            self.element.wait_for(state="visible", timeout=timeout)
            return True
        except PlaywrightTimeoutError:
            return False

    @property
    def text(self) -> str | None:
        return self.element.text_content()

    def get_attribute(self, name: str) -> str | None:
        return self.element.get_attribute(name)

    def with_formatted_selector(self, *args: str, **kwargs: str) -> BaseElement:
        """Return a new wrapper instance with a formatted string selector without mutating state."""
        if not isinstance(self._raw_selector, str):
            raise TypeError(
                "with_formatted_selector() is only available for string-based CSS/XPath selectors."
            )
        formatted = self._raw_selector.format(*args, **kwargs)
        return self.__class__(self.page, formatted)

    @contextmanager
    def format(self, *args: str, **kwargs: str) -> Iterator[BaseElement]:
        """Context manager temporarily formatting a string selector on this instance."""
        if not isinstance(self._raw_selector, str):
            raise TypeError("format() is only available for string-based CSS/XPath selectors.")
        original_selector = self._raw_selector
        original_repr = self.selector_repr
        original_locator = self.locator
        formatted = original_selector.format(*args, **kwargs)
        try:
            self.selector_repr = formatted
            self.locator = self.page.locator(formatted)
            yield self
        finally:
            self.selector_repr = original_repr
            self.locator = original_locator
