from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from config.config import Config


class DriverManager:
    """Centralized WebDriver management"""
    
    @staticmethod
    def create_driver():
        """Create and return appropriate WebDriver instance"""
        browser = Config.BROWSER
        
        if browser == 'chrome':
            return DriverManager._create_chrome_driver()
        elif browser == 'firefox':
            return DriverManager._create_firefox_driver()
        elif browser == 'edge':
            return DriverManager._create_edge_driver()
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def _create_chrome_driver():
        """Create Chrome WebDriver"""
        options = ChromeOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless=new')
        
        for arg in Config.CHROME_OPTIONS:
            options.add_argument(arg)
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        DriverManager._configure_driver(driver)
        return driver
    
    @staticmethod
    def _create_firefox_driver():
        """Create Firefox WebDriver"""
        options = FirefoxOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        DriverManager._configure_driver(driver)
        return driver
    
    @staticmethod
    def _create_edge_driver():
        """Create Edge WebDriver"""
        options = EdgeOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless=new')
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)
        DriverManager._configure_driver(driver)
        return driver
    
    @staticmethod
    def _configure_driver(driver):
        """Configure WebDriver with common settings"""
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        driver.maximize_window()

