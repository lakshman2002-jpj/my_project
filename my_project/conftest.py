'''
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
from selenium.webdriver.chrome.service import Service

@pytest.fixture(scope="class")
def my_chrome_driver(request):
    download_dir =os.path.join(os.getcwd(),"downloads")
    if not os.path.exists(download_dir):
        os.makedirs(download_dir)

    # setup
    options = Options()
    perfs ={
        "download.default_directory": download_dir,
        "download.promt_for_download": False,
        "directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    options.add_experimental_option("perfs",perfs)
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options,service=Service)
    driver.implicitly_wait(5)                     # global wait
    driver.get("https://practicetestautomation.com/practice-test-login/")

    request.cls.driver = driver                   # make driver available in test class
    yield                                          # teardown starts here
    driver.quit()
'''

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

@pytest.fixture(scope="class")
def my_chrome_driver(request):
    # create a downloads folder in the current working directory
    download_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(download_dir, exist_ok=True)

    # Chrome options
    options = Options()
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,   # typo fixed
        "directory_upgrade": True,
        "safebrowsing.enabled": True,
    }
    options.add_experimental_option("prefs", prefs)   # “prefs” not “perfs”
    options.add_argument("--start-maximized")

    # If chromedriver isn’t on PATH, point to it explicitly:
    # service = Service(executable_path=r"C:\path\to\chromedriver.exe")
    service = Service()   # assumes driver is on system PATH

    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)          # global wait

    request.cls.driver = driver        # make driver reachable in test class
    yield                               # test runs here
    driver.quit()                       # teardown
