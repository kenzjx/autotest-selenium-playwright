import { test as base, Page } from '@playwright/test';
import { BasePage } from '../pages/BasePage';
import { TestHelper } from '../utils/TestHelper';

// Extend basic test by providing our custom fixtures
type MyFixtures = {
  basePage: BasePage;
  testHelper: TestHelper;
};

export const test = base.extend<MyFixtures>({
  basePage: async ({ page }, use) => {
    await use(new BasePage(page));
  },

  testHelper: async ({ page }, use) => {
    await use(new TestHelper(page));
  },
});

export { expect } from '@playwright/test';

