import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Centralized configuration management"""
    
    # Browser settings
    BROWSER = os.getenv('BROWSER', 'chrome').lower()
    HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', '10'))
    EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', '30'))
    PAGE_LOAD_TIMEOUT = int(os.getenv('PAGE_LOAD_TIMEOUT', '60'))
    
    # Environment settings
    BASE_URL = os.getenv('BASE_URL', 'https://example.com')
    TEST_ENV = os.getenv('TEST_ENV', 'dev')
    
    # Report settings
    REPORT_PATH = os.getenv('REPORT_PATH', 'reports')
    SCREENSHOT_ON_FAILURE = os.getenv('SCREENSHOT_ON_FAILURE', 'true').lower() == 'true'
    VIDEO_ON_FAILURE = os.getenv('VIDEO_ON_FAILURE', 'false').lower() == 'true'
    
    # Browser options
    CHROME_OPTIONS = [
        '--start-maximized',
        '--disable-blink-features=AutomationControlled',
        '--disable-dev-shm-usage',
        '--no-sandbox'
    ]
    
    @staticmethod
    def get_report_path():
        """Create reports directory if not exists"""
        if not os.path.exists(Config.REPORT_PATH):
            os.makedirs(Config.REPORT_PATH)
        return Config.REPORT_PATH

