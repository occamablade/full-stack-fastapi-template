from playwright.sync_api import Page, expect, Locator


class ItemPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.edit_dialog = page.get_by_role("dialog", name="Edit Item", exact=True)

    def open(self) -> None:
        self.page.get_by_role("link", name="Items", exact=True).click()

    def create_item(self, title: str, description: str) -> None:
        self.page.get_by_role("button", name="Add Item", exact=True).click()

        dialog = self.page.get_by_role("dialog", name="Add Item", exact=True)
        expect(dialog).to_be_visible()
        dialog.get_by_placeholder("Title", exact=True).fill(title)
        dialog.get_by_label("Description", exact=True).fill(description)
        dialog.get_by_role("button", name="Save", exact=True).click()
    
    def open_edit_dialog(self, title: str) -> Locator:
        title_cell = self.page.get_by_role("cell", name=title, exact=True)
        row = self.page.get_by_role("row").filter(has=title_cell)
        row.locator('button[aria-haspopup="menu"]').click()
        self.page.get_by_role("menuitem", name="Edit Item", exact=True).click()
        return self.edit_dialog
    
    def save_edited_title(self, new_title: str) -> None:
        self.edit_dialog.get_by_placeholder("Title", exact=True).fill(new_title)
        self.edit_dialog.get_by_role("button", name="Save", exact=True).click()
        
    def open_delete_dialog(self, title: str) -> Locator:
        self._open_item_menu(title)
        self.page.get_by_role("menuitem", name="Delete Item", exact=True).click()
        return self.page.get_by_role("dialog", name="Delete Item", exact=True)
    
    def _open_item_menu(self, title: str):
        title_cell = self.page.get_by_role("cell", name=title, exact=True)
        row = self.page.get_by_role("row").filter(has=title_cell)
        row.locator('button[aria-haspopup="menu"]').click()