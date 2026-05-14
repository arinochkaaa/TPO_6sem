import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

def pytest_addoption(parser):
    """Добавляем возможность выбора браузера через командную строку"""
    parser.addoption(
        "--browser", 
        action="store", 
        default="chrome", 
        help="Browser: chrome or firefox"
    )

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--incognito")
        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")
        
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()), 
            options=options
        )
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--private")
        options.set_preference("dom.webnotifications.enabled", False)
        
        driver = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Unknown browser: {browser}")
    
    driver.implicitly_wait(10)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()
    print("\nБраузер закрыт")