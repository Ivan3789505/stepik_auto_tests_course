# import pytest
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# @pytest.fixture(scope="function")
# def browser():
#     print("\nstart browser for test..")
#     browser = webdriver.Chrome()
#     yield browser
#     print("\nquit browser..")
#     browser.quit()


import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


# def pytest_addoption(parser):
#     parser.addoption('--browser_name', action='store', default=None,
#                      help="Choose browser: chrome or firefox")


def pytest_addoption(parser):
    parser.addoption("--language", action="store", default="en-US",
        help="Language for browser Accept-Language header (e.g., ru, en-US)")
    parser.addoption("--browser_name", action="store", default="chrome",
                     help="Choose browser: chrome or firefox")

@pytest.fixture(scope="function")
def browser(request):
    user_language = request.config.getoption("--language")
    browser_name = request.config.getoption("browser_name")
    browser = None
    if browser_name == "chrome":
        options = Options()
        options.add_experimental_option("prefs", {"intl.accept_languages": user_language})
        browser = webdriver.Chrome(options=options)
        
        # print("\nstart chrome browser for test..")
        # browser = webdriver.Chrome()
    elif browser_name == "firefox":
        options = Options()
        options.add_experimental_option("prefs", {"intl.accept_languages": user_language})
        browser = webdriver.Chrome(options=options)
                
        # print("\nstart firefox browser for test..")
        # browser = webdriver.Firefox()
    else:
        raise pytest.UsageError("--browser_name should be chrome or firefox")
    yield browser
    print("\nquit browser..")
    browser.quit()


# options = Options()
# options.add_experimental_option('prefs', {'intl.accept-languages': en})
# browser = webdriver.Chrome(options=options)