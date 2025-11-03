import { test, expect } from '../fixtures/customFixtures';

test.describe('Example Test Suite', () => {
  
  test('should navigate to homepage', async ({ basePage, page }) => {
    await basePage.navigateTo();
    
    const currentUrl = await basePage.getCurrentUrl();
    expect(currentUrl).toContain('example.com');
  });

  test('should get page title', async ({ basePage }) => {
    await basePage.navigateTo();
    
    const title = await basePage.getTitle();
    expect(title).toBeTruthy();
  });

  test('should verify page element is visible', async ({ basePage }) => {
    await basePage.navigateTo();
    
    // Wait for page to load
    await basePage.waitForSelector('body');
    
    const isBodyVisible = await basePage.isVisible('body');
    expect(isBodyVisible).toBe(true);
  });

  test('should generate random email', async ({ testHelper }) => {
    const email = testHelper.generateRandomEmail();
    expect(email).toContain('@example.com');
    expect(email).toContain('test');
  });

  test('should generate random string', async ({ testHelper }) => {
    const randomString = testHelper.generateRandomString(20);
    expect(randomString.length).toBe(20);
  });

});

