from selenium.webdriver.common.by import By
from utils.element_helper import ElementHelper
from config.config import Config


class BasePage:
    """Base Page Object Model class"""
    
    def __init__(self, driver):
        self.driver = driver
        self.helper = ElementHelper(driver)
        self.base_url = Config.BASE_URL
    
    def navigate_to(self, url=None):
        """Navigate to specified URL"""
        if url:
            self.driver.get(url)
        else:
            self.driver.get(self.base_url)
    
    def get_title(self):
        """Get page title"""
        return self.driver.title
    
    def get_current_url(self):
        """Get current URL"""
        return self.driver.current_url
    
    def go_back(self):
        """Navigate back"""
        self.driver.back()
    
    def go_forward(self):
        """Navigate forward"""
        self.driver.forward()
    
    def refresh_page(self):
        """Refresh current page"""
        self.driver.refresh()
    
    def switch_to_window(self, window_index):
        """Switch to window by index"""
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[window_index])
    
    def switch_to_frame(self, locator):
        """Switch to frame"""
        frame = self.helper.find_element(locator)
        self.driver.switch_to.frame(frame)
    
    def switch_to_default_content(self):
        """Switch back to default content"""
        self.driver.switch_to.default_content()
    
    def accept_alert(self):
        """Accept alert"""
        self.driver.switch_to.alert.accept()
    
    def dismiss_alert(self):
        """Dismiss alert"""
        self.driver.switch_to.alert.dismiss()
    
    def get_alert_text(self):
        """Get alert text"""
        return self.driver.switch_to.alert.text
    
    def take_screenshot(self, filepath):
        """Take screenshot"""
        self.driver.save_screenshot(filepath)
    
    def execute_javascript(self, script, *args):
        """Execute JavaScript"""
        return self.driver.execute_script(script, *args)
    
    def wait_for_page_load(self):
        """Wait for page to load completely"""
        self.execute_javascript("return document.readyState") == "complete"
    
    def is_element_present(self, locator):
        """Check if element is present"""
        return self.helper.is_displayed(locator)

