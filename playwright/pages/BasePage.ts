import { Page, Locator } from '@playwright/test';

export class BasePage {
  protected page: Page;
  protected baseUrl: string;

  constructor(page: Page) {
    this.page = page;
    this.baseUrl = 'https://example.com';
  }

  async navigateTo(url?: string): Promise<void> {
    if (url) {
      await this.page.goto(url);
    } else {
      await this.page.goto(this.baseUrl);
    }
  }

  async getTitle(): Promise<string> {
    return await this.page.title();
  }

  async getCurrentUrl(): Promise<string> {
    return this.page.url();
  }

  async goBack(): Promise<void> {
    await this.page.goBack();
  }

  async goForward(): Promise<void> {
    await this.page.goForward();
  }

  async refreshPage(): Promise<void> {
    await this.page.reload();
  }

  async click(locator: string, options?: { timeout?: number }): Promise<void> {
    await this.page.click(locator, options);
  }

  async fill(locator: string, value: string, options?: { timeout?: number }): Promise<void> {
    await this.page.fill(locator, value, options);
  }

  async getText(locator: string): Promise<string> {
    return await this.page.textContent(locator) || '';
  }

  async isVisible(locator: string, timeout?: number): Promise<boolean> {
    try {
      await this.page.waitForSelector(locator, { state: 'visible', timeout });
      return true;
    } catch {
      return false;
    }
  }

  async isHidden(locator: string, timeout?: number): Promise<boolean> {
    try {
      await this.page.waitForSelector(locator, { state: 'hidden', timeout });
      return true;
    } catch {
      return false;
    }
  }

  async waitForSelector(locator: string, options?: { state?: 'visible' | 'hidden' | 'attached' | 'detached', timeout?: number }): Promise<void> {
    await this.page.waitForSelector(locator, options);
  }

  async waitForTimeout(timeout: number): Promise<void> {
    await this.page.waitForTimeout(timeout);
  }

  async scrollToElement(locator: string): Promise<void> {
    await this.page.locator(locator).scrollIntoViewIfNeeded();
  }

  async hover(locator: string): Promise<void> {
    await this.page.hover(locator);
  }

  async doubleClick(locator: string): Promise<void> {
    await this.page.dblclick(locator);
  }

  async rightClick(locator: string): Promise<void> {
    await this.page.click(locator, { button: 'right' });
  }

  async selectOption(locator: string, values: string | string[]): Promise<void> {
    await this.page.selectOption(locator, values);
  }

  async check(locator: string): Promise<void> {
    await this.page.check(locator);
  }

  async uncheck(locator: string): Promise<void> {
    await this.page.uncheck(locator);
  }

  async uploadFile(locator: string, filePath: string): Promise<void> {
    await this.page.setInputFiles(locator, filePath);
  }

  async getAttribute(locator: string, attribute: string): Promise<string | null> {
    return await this.page.getAttribute(locator, attribute);
  }

  async getAllLocator(locator: string): Promise<Locator[]> {
    return await this.page.locator(locator).all();
  }

  async switchToNewTab(): Promise<Page> {
    const [newPage] = await Promise.all([
      this.page.context().waitForEvent('page'),
    ]);
    return newPage;
  }

  async closeTab(page: Page): Promise<void> {
    await page.close();
  }

  async takeScreenshot(filepath: string): Promise<void> {
    await this.page.screenshot({ path: filepath, fullPage: true });
  }

  async executeJavaScript(script: string): Promise<any> {
    return await this.page.evaluate(script);
  }
}

