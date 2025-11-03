from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.config import Config


class ElementHelper:
    """Helper class for element interactions with explicit waits"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
    
    def find_element(self, locator, timeout=None):
        """
        Find element with explicit wait
        Args:
            locator: tuple (By.ID, 'element_id') or string
            timeout: optional timeout override
        Returns:
            WebElement
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        
        if isinstance(locator, str):
            locator = self._parse_locator(locator)
        
        try:
            return wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Element not found: {locator}")
    
    def find_elements(self, locator, timeout=None):
        """Find multiple elements with explicit wait"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        
        if isinstance(locator, str):
            locator = self._parse_locator(locator)
        
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator):
        """Click element with explicit wait"""
        if isinstance(locator, str):
            locator = self._parse_locator(locator)
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def send_keys(self, locator, text, clear_first=True):
        """Send keys to element with explicit wait"""
        element = self.find_element(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Get text from element with explicit wait"""
        element = self.find_element(locator)
        return element.text
    
    def is_displayed(self, locator):
        """Check if element is displayed"""
        try:
            element = self.find_element(locator, timeout=5)
            return element.is_displayed()
        except TimeoutException:
            return False
    
    def is_enabled(self, locator):
        """Check if element is enabled"""
        try:
            element = self.find_element(locator, timeout=5)
            return element.is_enabled()
        except TimeoutException:
            return False
    
    def wait_for_url_contains(self, text, timeout=None):
        """Wait for URL to contain specified text"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.url_contains(text))
    
    def wait_for_element_invisible(self, locator, timeout=None):
        """Wait for element to be invisible"""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))
    
    def scroll_to_element(self, locator):
        """Scroll to element"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    @staticmethod
    def _parse_locator(locator_str):
        """Parse locator string to tuple"""
        parts = locator_str.split('=', 1)
        if len(parts) != 2:
            raise ValueError(f"Invalid locator format: {locator_str}")
        
        locator_type = parts[0].upper()
        if locator_type == 'ID':
            return (By.ID, parts[1])
        elif locator_type == 'NAME':
            return (By.NAME, parts[1])
        elif locator_type == 'CLASS_NAME':
            return (By.CLASS_NAME, parts[1])
        elif locator_type == 'TAG_NAME':
            return (By.TAG_NAME, parts[1])
        elif locator_type == 'LINK_TEXT':
            return (By.LINK_TEXT, parts[1])
        elif locator_type == 'PARTIAL_LINK_TEXT':
            return (By.PARTIAL_LINK_TEXT, parts[1])
        elif locator_type == 'CSS':
            return (By.CSS_SELECTOR, parts[1])
        elif locator_type == 'XPATH':
            return (By.XPATH, parts[1])
        else:
            raise ValueError(f"Unknown locator type: {locator_type}")

