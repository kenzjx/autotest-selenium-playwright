import pytest
import os
import sys
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.driver_manager import DriverManager
from config.config import Config


@pytest.fixture(scope='function')
def driver(request):
    """WebDriver fixture"""
    driver = DriverManager.create_driver()
    
    yield driver
    
    # Teardown
    if Config.SCREENSHOT_ON_FAILURE and request.node.rep_call.failed:
        screenshot_dir = Config.get_report_path()
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        screenshot_path = os.path.join(screenshot_dir, f'screenshot_{timestamp}.png')
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved: {screenshot_path}")
    
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Make test result report"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(autouse=True)
def setup_teardown():
    """Setup and teardown for each test"""
    # Setup
    yield
    # Teardown (if needed)

