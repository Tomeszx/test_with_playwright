from playwright.sync_api import Page
from model.elements.base_element import BaseElement


class Element(BaseElement):

    def __init__(self, page: Page, selector: str):
        super(Element, self).__init__(page, selector)
