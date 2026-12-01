from playwright.sync_api import Locator, Page

from model.elements.base_element import BaseElement


class Input(BaseElement):
    def __init__(self, page: Page, selector: str | Locator) -> None:
        super().__init__(page, selector)

    @property
    def value(self) -> str:
        return self.element.input_value()

    @value.setter
    def value(self, value: str) -> None:
        self.element.fill(value)

    @value.deleter
    def value(self) -> None:
        self.element.clear()

    def fill(self, value: str) -> None:
        self.element.fill(value)

    def clear(self) -> None:
        self.element.clear()
