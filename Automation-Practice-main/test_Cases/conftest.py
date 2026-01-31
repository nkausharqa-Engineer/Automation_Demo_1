'''# from selenium import webdriver
# import pytest

# @pytest.fixture()
# def setup():
#     driver = webdriver.Chrome()
#     return driver      


import pickle
import pytest
from selenium import webdriver

browser = None

@pytest.fixture()
def setup(browser):
    driver = None
    
    if browser == 'chrome':
        driver = webdriver.Chrome()
        print("Launching Chrome browser")
    elif browser == 'firefox':
        driver = webdriver.Firefox()
        print("Launching Firefox browser")
    else:
        # Default browser (Chrome) if no browser specified
        driver = webdriver.Chrome()
        print("Launching default Chrome browser")
    
    driver.maximize_window() 
    yield driver              
    driver.quit()       

def pytest_addoption(parser):
    parser.addoption("--browser")  

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")



def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata["Project Name"] = "Automation_SD_Fm"
        config._metadata["Module Name"] = "Customers"
        config._metadata["Tester"] 
'''

import pytest
import pickle
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture(scope="session")
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture(scope="session")
def driver(browser):
    if browser == "chrome":
        driver = webdriver.Chrome()
        print("Launching Chrome browser")
    elif browser == "firefox":
        driver = webdriver.Firefox()
        print("Launching Firefox browser")
    else:
        driver = webdriver.Chrome()
        print("Launching default Chrome browser")

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def logged_in_driver(driver):
    driver.get("https://example.com")

    with open("cookies.pkl", "rb") as file:
        cookies = pickle.load(file)

    for cookie in cookies:
        driver.add_cookie(cookie)

    driver.refresh()
    return driver
