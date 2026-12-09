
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

def test_edit_item(items_client, page: Page, authenticated_user):
    title = "Блокнот"
    created = items_client.create_item({"title": title})
    assert created.status_code == 200, created.text
    
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(authenticated_user.email, authenticated_user.password)

    greeting = page.get_by_role(
        "heading", name=f"Hi, {authenticated_user.name} 👋", exact=True
    )
    expect(greeting).to_be_visible()
    
    item_page = ItemPage(page)
    item_page.open()
    dialog = item_page.open_edit_dialog(title)
    expect(dialog.get_by_placeholder("Title", exact=True)).to_have_value(title)
    
    new_title = "Блокнот обновлён"
    item_page.save_edited_title(new_title)
    
    expect(page.get_by_role("cell", name=new_title, exact=True)).to_be_visible()
    expect(page.get_by_role("cell", name=title, exact=True)).to_have_count(0)
    
    page.reload()
    expect(page.get_by_role("cell", name=new_title, exact=True)).to_be_visible()
