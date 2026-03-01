import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage
from data.urls import BASE_URL
from data.user_data import USER_EMAIL, USER_PASSWORD
from data.test_data import BUN_NAME, SAUCE_NAME, FILLING_NAME


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = Options()

        options.binary_location = r"E:\Chrome_146\chrome.exe"
        options.add_argument("--disable-sync")
        options.add_argument("--disable-background-networking")
        options.add_argument("--disable-features=PasswordLeakDetection")
        options.add_argument("--disable-features=PasswordManagerOnboarding")
        options.add_argument("--disable-client-side-phishing-detection")

        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        })

        options.add_argument("--disable-notifications")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-extensions")

        options.add_argument("--incognito")

        driver = webdriver.Chrome(options=options)

    else:
        driver = webdriver.Firefox()

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def authorized_user(driver):
    constructor = ConstructorPage(driver)
    constructor.open(BASE_URL)

    constructor.click_login_button()

    login_page = LoginPage(driver)
    login_page.login(USER_EMAIL, USER_PASSWORD)

    return constructor


@pytest.fixture
def created_order(driver, authorized_user):
    constructor = authorized_user

    constructor.add_ingredient_to_constructor(BUN_NAME)
    constructor.go_to_fillings()
    constructor.add_ingredient_to_constructor(FILLING_NAME)
    constructor.add_ingredient_to_constructor(SAUCE_NAME)

    constructor.place_order()
    order_number = constructor.get_order_number()

    constructor.close_order_modal()

    return order_number