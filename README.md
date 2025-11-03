# Base AutoTest Framework

Enterprise-grade automation testing framework supporting both Selenium (Python) and Playwright (TypeScript).

## 🚀 Overview

This project provides a complete automation testing framework with:
- **Selenium** framework using Python with Pytest
- **Playwright** framework using TypeScript
- Enterprise-grade architecture and best practices
- Comprehensive documentation and examples

## 📁 Project Structure

```
base-autotest/
├── selenium/                    # Selenium framework
│   ├── tests/                   # Test cases
│   ├── pages/                   # Page Object Model
│   ├── utils/                   # Utilities (driver_manager, element_helper)
│   ├── config/                  # Configuration files
│   └── reports/                 # Test reports
├── playwright/                  # Playwright framework
│   ├── tests/                   # Test cases
│   ├── pages/                   # Page Object Model
│   ├── utils/                   # Utilities
│   ├── fixtures/                # Custom fixtures
│   ├── config/                  # Configuration
│   └── reports/                 # Test reports
├── requirements.txt             # Python dependencies (root)
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## 🛠️ Prerequisites

- **Python 3.8+** for Selenium tests
- **Node.js 18+** for Playwright tests
- **Browser drivers** (automatically managed by webdriver-manager and Playwright)

## 📦 Installation

### Selenium Framework

1. Navigate to selenium directory:
```bash
cd selenium
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Playwright Framework

1. Navigate to playwright directory:
```bash
cd playwright
```

2. Install dependencies:
```bash
npm install
```

3. Install browsers:
```bash
npx playwright install
```

## ⚙️ Configuration

### Selenium Configuration

Edit `selenium/config/.env`:

```env
BROWSER=chrome
HEADLESS=false
BASE_URL=https://example.com
IMPLICIT_WAIT=10
EXPLICIT_WAIT=30
```

### Playwright Configuration

Edit `playwright/config/.env`:

```env
BROWSER=chromium
BASE_URL=https://example.com
HEADLESS=false
TIMEOUT=30000
```

## 🧪 Running Tests

### Selenium Tests

Run all tests:
```bash
cd selenium
pytest tests/
```

Run specific test file:
```bash
pytest tests/example_test.py
```

Run with HTML report:
```bash
pytest tests/ --html=reports/report.html --self-contained-html
```

Run with Allure:
```bash
pytest tests/ --alluredir=reports/allure-results
allure serve reports/allure-results
```

Run in parallel:
```bash
pytest tests/ -n auto
```

### Playwright Tests

Run all tests:
```bash
cd playwright
npm test
```

Run in headed mode:
```bash
npm run test:headed
```

Run with UI:
```bash
npm run test:ui
```

Run specific browser:
```bash
npm run test:chrome
npm run test:firefox
npm run test:webkit
```

View report:
```bash
npm run report
```

## 🏗️ Framework Architecture

### Selenium Framework

**Page Object Model (POM)**
- `pages/base_page.py`: Base class for all page objects
- Custom pages extend `BasePage` for reusability

**Utilities**
- `utils/driver_manager.py`: WebDriver initialization and management
- `utils/element_helper.py`: Enhanced element interactions with waits

**Configuration**
- `config/config.py`: Centralized configuration management
- `.env` file for environment variables

### Playwright Framework

**Page Object Model**
- `pages/BasePage.ts`: Base class for all page objects
- Type-safe page object implementation

**Fixtures**
- `fixtures/customFixtures.ts`: Custom test fixtures
- Pre-configured page objects and helpers

**Utilities**
- `utils/TestHelper.ts`: Helper methods for common operations

**Configuration**
- `config/config.ts`: Centralized configuration
- `playwright.config.ts`: Playwright configuration

## 📝 Writing Tests

### Selenium Example

```python
import pytest
from pages.base_page import BasePage
from config.config import Config

class TestLogin:
    def test_successful_login(self, driver):
        page = BasePage(driver)
        page.navigate_to(Config.BASE_URL)
        
        # Your test logic here
        assert driver.current_url == Config.BASE_URL
```

### Playwright Example

```typescript
import { test, expect } from '../fixtures/customFixtures';

test('should login successfully', async ({ basePage }) => {
  await basePage.navigateTo();
  const title = await basePage.getTitle();
  expect(title).toBeTruthy();
});
```

## 📊 Reporting

### Selenium
- **Pytest HTML**: `pytest tests/ --html=reports/report.html`
- **Allure**: `pytest --alluredir=reports/allure-results`

### Playwright
- **HTML Report**: Automatically generated in `reports/html`
- **Allure**: Integrated with allure-playwright
- **Trace Viewer**: `npx playwright show-trace trace.zip`

## 🔧 Best Practices

1. **Page Object Model**: Always use POM pattern
2. **Explicit Waits**: Use explicit waits instead of hard waits
3. **Data-Driven**: Keep test data separate from test logic
4. **Clean Code**: Follow SOLID principles
5. **Reporting**: Always generate reports
6. **Screenshots**: Capture on failures
7. **Parallel Execution**: Run tests in parallel when possible

## 🐛 Debugging

### Selenium
- Add breakpoints in IDE
- Use `--pdb` flag: `pytest --pdb`
- Check screenshots in `reports/`

### Playwright
- Use `--debug` flag: `npm run test:debug`
- Use Playwright Inspector: `playwright codegen`
- View traces: `npx playwright show-trace`

## 🤝 Contributing

1. Create feature branch
2. Write tests
3. Run linters
4. Submit pull request

## 📄 License

MIT License

## 👥 Support

For questions or issues, please contact the team.

