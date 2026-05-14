import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage

@pytest.mark.smoke
@pytest.mark.parametrize("item", ["Dress", "T-shirt", "Jeans"])
def test_search_product(driver, item):
    home_page = HomePage(driver)
    home_page.search_product(item)
    
    home_page.make_screenshot(f"search_{item}")
    
    products = driver.find_elements(*HomePage.PRODUCT_NAME)
    assert len(products) > 0, f"Товар {item} не найден!"

@pytest.mark.regression
def test_cookie_check(driver):
    home_page = HomePage(driver)
    driver.get("https://automationexercise.com/")
    
    cookies = home_page.get_cookies()
    print(f"\n=== ИНФОРМАЦИЯ О COOKIE ===")
    print(f"Всего cookie: {len(cookies)}")
    for cookie in cookies:
        print(f"  - {cookie.get('name')}: {cookie.get('value')[:50]}...")
    import json
    with open("cookies_dump.json", "w") as f:
        json.dump(cookies, f, indent=2)
    
    assert len(cookies) > 0

@pytest.mark.skip(reason="Функционал в разработке")
def test_future_feature(driver):
    pass

@pytest.mark.xfail(reason="Известный баг с версткой")
def test_broken_feature(driver):
    assert 1 == 2

@pytest.mark.regression
@pytest.mark.parametrize("language", ["en", "ru"])
def test_language_version(driver, language):
    """Параметризация: тестирование разных языковых версий"""
    home_page = HomePage(driver)
    
    if language == "en":
        driver.get("https://automationexercise.com/")
        expected_title = "Automation Exercise"
    else:
        driver.get("https://automationexercise.com/?lang=ru")
        expected_title = "Automation Exercise" 
    
    home_page.make_screenshot(f"homepage_{language}")
    
    assert expected_title in driver.title, f"Языковая версия {language} не загружена"