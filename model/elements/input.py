from playwright.sync_api import Locator, Page

from model.elements.base_element import BaseElement


class Input(BaseElement):
    def __init__(self, page: Page, selector: str | Locator):
        super().__init__(page, selector)

    @property
    def value(self) -> str:
        return self.element.input_value()

    @value.setter
    def value(self, value: str) -> None:
        self.locator.fill(value)

    @value.deleter
    def value(self) -> None:
        self.locator.clear()

    def fill(self, value: str) -> None:
        self.locator.fill(value)
