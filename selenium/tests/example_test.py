import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.base_page import BasePage
from config.config import Config


class TestExample:
    """Example test class"""
    
    def test_navigate_to_homepage(self, driver):
        """Test navigating to homepage"""
        page = BasePage(driver)
        page.navigate_to(Config.BASE_URL)
        
        assert driver.current_url == Config.BASE_URL
        print(f"Successfully navigated to {Config.BASE_URL}")
    
    def test_page_title(self, driver):
        """Test page title"""
        page = BasePage(driver)
        page.navigate_to(Config.BASE_URL)
        
        title = page.get_title()
        assert title is not None and title != ""
        print(f"Page title: {title}")

