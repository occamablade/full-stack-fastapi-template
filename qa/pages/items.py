from playwright.sync_api import Page, expect


class ItemPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        self.page.get_by_role("link", name="Items", exact=True).click()

    def create_item(self, title: str, description: str) -> None:
        self.page.get_by_role("button", name="Add Item", exact=True).click()

        dialog = self.page.get_by_role("dialog", name="Add Item", exact=True)
        expect(dialog).to_be_visible()
        dialog.get_by_placeholder("Title", exact=True).fill(title)
        dialog.get_by_label("Description", exact=True).fill(description)
        dialog.get_by_role("button", name="Save", exact=True).click()