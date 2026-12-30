from playwright.sync_api import Page, expect, sync_playwright

def get_cierra_email():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://demoqa.com/webtables")

        rows = page.locator(".rt-tr-group")

        cierra_row = rows.filter(has_text="Cierra")

        email = cierra_row.locator(".rt-td").nth(3)

        expect(email).to_have_text("cierra@example.com")

        print("Cierra's email:", email.inner_text())

        browser.close()

def test_Login(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_role("textbox", name="Username").fill("standard_user")
    page.get_by_role("textbox", name="Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.get_by_text("Products")).to_be_visible()
    expect(page.locator(".inventory_item")).to_have_count(6)
    page.wait_for_timeout(2000)
    expect(page.locator("#add-to-cart-sauce-labs-backpack")).to_be_visible()
    expect(page.locator("#add-to-cart-sauce-labs-backpack")).to_be_enabled()


if __name__ == "__main__":
    get_cierra_email()