from contextlib import contextmanager
from typing import Generator, Iterator
from playwright.sync_api import Page, Locator, expect

class BaseElement:
    """Base Element class"""

    def __init__(self, page: Page, selector: str):
        self.page = page
        self.selector = selector
        self.locator = self.page.locator(selector)

    def __repr__(self) -> str:
        return f'{self.selector=}'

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

    @contextmanager
    def format(self, *args: str, **kwargs: str) -> Generator['BaseElement', None, None]:
        original_selector = self.selector
        try:
            self.selector = original_selector.format(*args, **kwargs)
            self.locator = self.page.locator(self.selector)
            yield self
        finally:
            self.selector = original_selector
            self.locator = self.page.locator(self.selector)

    def is_clickable(self, timeout: int = 5000) -> bool:
        return self.element.is_enabled(timeout=timeout)

    def is_visible(self, timeout: int = 5000) -> bool:
        return self.element.is_visible(timeout=timeout)

    def wait_for_clickability(self, timeout: int = 5000) -> Locator:
        self.element.wait_for(timeout=timeout)
        return self.element

    @property
    def text(self) -> str | None:
        return self.element.text_content()

    def get_attribute(self, name: str) -> str | None:
        return self.element.get_attribute(name)
