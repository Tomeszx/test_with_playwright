from playwright.sync_api import Locator, Page

from model.elements.base_element import BaseElement


class Element(BaseElement):
    def __init__(self, page: Page, selector: str | Locator) -> None:
        super().__init__(page, selector)
