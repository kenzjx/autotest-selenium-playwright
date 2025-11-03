import * as dotenv from 'dotenv';
import * as path from 'path';

dotenv.config({ path: path.resolve(__dirname, '.env') });

export class Config {
  static readonly BROWSER = process.env.BROWSER || 'chromium';
  static readonly BASE_URL = process.env.BASE_URL || 'https://example.com';
  static readonly TEST_ENV = process.env.TEST_ENV || 'dev';
  static readonly HEADLESS = process.env.HEADLESS === 'true';
  static readonly SLOW_MO = parseInt(process.env.SLOW_MO || '0');
  static readonly TIMEOUT = parseInt(process.env.TIMEOUT || '30000');
  
  static readonly SCREENSHOT_ON_FAILURE = process.env.SCREENSHOT_ON_FAILURE !== 'false';
  static readonly VIDEO_ON_FAILURE = process.env.VIDEO_ON_FAILURE === 'true';
  
  // Retry configuration
  static readonly RETRIES = parseInt(process.env.RETRIES || '0');
  
  // Viewport settings
  static readonly VIEWPORT_WIDTH = parseInt(process.env.VIEWPORT_WIDTH || '1920');
  static readonly VIEWPORT_HEIGHT = parseInt(process.env.VIEWPORT_HEIGHT || '1080');
  
  // Browser options
  static readonly BROWSER_OPTIONS = {
    chromium: {
      args: [
        '--start-maximized',
        '--disable-blink-features=AutomationControlled',
        '--disable-dev-shm-usage',
        '--no-sandbox'
      ]
    },
    firefox: {
      args: []
    },
    webkit: {
      args: []
    }
  };
}

