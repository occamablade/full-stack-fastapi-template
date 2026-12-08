from playwright.sync_api import Page, expect

from qa.pages.login import LoginPage


def test_login_rejects_wrong_password(authenticated_user, page: Page):
    
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(authenticated_user.email, "wrong-password-for-test")
    
    expect(page.get_by_text("Incorrect email or password", exact=True)).to_be_visible()
    expect(page).to_have_url("http://localhost:8000/login")
    
    