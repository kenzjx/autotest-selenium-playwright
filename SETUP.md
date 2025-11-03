# Setup Guide - Base AutoTest Framework

## Quick Start

### 1. Selenium Setup (Python)

```bash
# Navigate to selenium directory
cd selenium

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from example
# Copy selenium/config/.env.example to selenium/config/.env and modify values

# Run tests
pytest tests/
```

### 2. Playwright Setup (TypeScript)

```bash
# Navigate to playwright directory
cd playwright

# Install dependencies
npm install

# Install browsers
npx playwright install

# Create .env file
# Copy playwright/config/.env.example to playwright/config/.env and modify values

# Run tests
npm test
```

## Environment Configuration

### Selenium .env File

Create `selenium/config/.env`:

```env
BROWSER=chrome
HEADLESS=false
IMPLICIT_WAIT=10
EXPLICIT_WAIT=30
PAGE_LOAD_TIMEOUT=60
BASE_URL=https://example.com
TEST_ENV=dev
REPORT_PATH=reports
SCREENSHOT_ON_FAILURE=true
VIDEO_ON_FAILURE=false
```

### Playwright .env File

Create `playwright/config/.env`:

```env
BROWSER=chromium
BASE_URL=https://example.com
TEST_ENV=dev
HEADLESS=false
SLOW_MO=0
TIMEOUT=30000
RETRIES=0
VIEWPORT_WIDTH=1920
VIEWPORT_HEIGHT=1080
SCREENSHOT_ON_FAILURE=true
VIDEO_ON_FAILURE=false
```

## Common Issues

### Issue: Python not found
**Solution**: Install Python 3.8+ from python.org

### Issue: Node.js not found
**Solution**: Install Node.js 18+ from nodejs.org

### Issue: Browser drivers not found
**Solution**: 
- For Selenium: webdriver-manager handles it automatically
- For Playwright: Run `npx playwright install`

### Issue: Import errors
**Solution**: Make sure you've activated the virtual environment (Selenium) and installed dependencies

### Issue: Permission denied
**Solution**: Run commands as administrator (Windows) or with sudo (Linux)

## Next Steps

1. Review `README.md` for detailed documentation
2. Look at example tests in `tests/` directory
3. Start writing your own tests
4. Configure reporting as needed

