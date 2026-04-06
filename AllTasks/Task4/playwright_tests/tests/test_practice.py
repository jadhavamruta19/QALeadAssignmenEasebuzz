import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://rahulshettyacademy.com/AutomationPractice/"

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # set headless=True for CI
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

def test_checkboxes_dropdown_buttons(page):
    # Go to URL
    page.goto(BASE_URL)

    # 1️⃣ Checkboxes
    checkbox1 = page.locator("#checkBoxOption1")
    checkbox2 = page.locator("#checkBoxOption2")

    checkbox1.check()
    checkbox2.check()
    assert checkbox1.is_checked()
    assert checkbox2.is_checked()

    checkbox1.uncheck()
    assert not checkbox1.is_checked()

    # 2️⃣ Radio buttons
    radio_button = page.locator("input[value='radio2']")
    radio_button.check()
    assert radio_button.is_checked()

    # 3️⃣ Dropdown
    dropdown = page.locator("#dropdown-class-example")
    dropdown.select_option("option2")
    selected_value = dropdown.input_value()
    assert selected_value == "option2"

    # 4️⃣ Alert button
    page.locator("#alertbtn").click()
    alert_text = page.on("dialog", lambda dialog: dialog.message)
    page.once("dialog", lambda dialog: dialog.accept())