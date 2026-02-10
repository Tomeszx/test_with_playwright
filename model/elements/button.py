from playwright.sync_api import Page
from model.elements.base_element import BaseElement


class Button(BaseElement):

    def __init__(self, page: Page, selector: str):
        super(Button, self).__init__(page, selector)
