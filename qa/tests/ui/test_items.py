
from playwright.sync_api import Page, expect

from qa.pages.items import ItemPage
from qa.pages.login import LoginPage


def test_create_item(page: Page, authenticated_user) -> None:
    title = f"UI item {authenticated_user.run_id}"
    description = "Created through the browser"

    login_page = LoginPage(page)
    login_page.open()
    login_page.login(authenticated_user.email, authenticated_user.password)

    greeting = page.get_by_role(
        "heading", name=f"Hi, {authenticated_user.name} 👋", exact=True
    )
    expect(greeting).to_be_visible()

    item_page = ItemPage(page)
    item_page.open()
    expect(page.get_by_role("heading", name="Items", exact=True)).to_be_visible()
    item_page.create_item(title, description)

    expect(page.get_by_role("cell", name=title, exact=True)).to_be_visible()
