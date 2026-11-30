from playwright.sync_api import Page
from model.elements.base_element import BaseElement


class Input(BaseElement):

    def __init__(self, page: Page, selector: str):
        super(Input, self).__init__(page, selector)

    @property
    def value(self) -> str | None:
        return self.get_attribute('value')

    @value.setter
    def value(self, value: str) -> None:
        self.locator.fill(value)

    @value.deleter
    def value(self) -> None:
        self.locator.clear()
