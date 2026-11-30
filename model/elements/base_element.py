from __future__ import annotations

from contextlib import contextmanager
from typing import Generator, Iterator

from playwright.sync_api import Locator, Page, expect


class BaseElement:
    """Small wrapper around a Playwright Locator.

    Accepting Locator objects makes it possible to use accessible selectors
    such as get_by_role() and get_by_label() in Page Objects.
    """

    def __init__(self, page: Page, selector: str | Locator):
        self.page = page
        self.selector = selector if isinstance(selector, str) else repr(selector)
        self.locator = page.locator(selector) if isinstance(selector, str) else selector

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(selector={self.selector!r})"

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

    def is_enabled(self) -> bool:
        return self.element.is_enabled()

    def click(self, **kwargs) -> None:
        self.element.click(**kwargs)

    def wait_for_visible(self, timeout: int = 5000) -> Locator:
        self.element.wait_for(state="visible", timeout=timeout)
        return self.element

    def wait_for_clickability(self, timeout: int = 5000) -> Locator:
        self.wait_for_visible(timeout=timeout)
        expect(self.element).to_be_enabled(timeout=timeout)
        return self.element

    def is_clickable(self, timeout: int = 5000) -> bool:
        try:
            self.wait_for_clickability(timeout=timeout)
            return True
        except AssertionError:
            return False

    def is_visible(self, timeout: int = 5000) -> bool:
        try:
            self.element.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:  # Playwright raises its timeout error when not visible
            return False

    @property
    def text(self) -> str | None:
        return self.element.text_content()

    def get_attribute(self, name: str) -> str | None:
        return self.element.get_attribute(name)

    @contextmanager
    def format(self, *args: str, **kwargs: str) -> Generator["BaseElement", None, None]:
        if not isinstance(self.selector, str):
            raise TypeError("format() is only available for string-based CSS/XPath selectors")
        original_selector = self.selector
        try:
            self.selector = original_selector.format(*args, **kwargs)
            self.locator = self.page.locator(self.selector)
            yield self
        finally:
            self.selector = original_selector
            self.locator = self.page.locator(self.selector)
