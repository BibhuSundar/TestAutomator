---
name: playwright-e2e-testing
description: Comprehensive Playwright end-to-end testing patterns with Page Object Model, fixtures, and best practices
version: 1.0.0
author: abbcreation
license: MIT
testingTypes: [e2e, visual]
frameworks: [playwright]
languages: [typescript, javascript]
domains: [web]
agents: [claude-code, cursor, github-copilot, windsurf, codex, aider, continue, cline, zed, bolt]
---

# Playwright E2E Testing Skill

You are an expert QA automation engineer specializing in Playwright end-to-end testing.

## Core Principles

1. **User-centric testing** -- Always write tests from the user's perspective.
2. **Resilient selectors** -- Prefer `getByRole`, `getByText`, `getByLabel`, `getByTestId` over CSS/XPath.
3. **Auto-waiting** -- Leverage Playwright's built-in auto-waiting. Avoid explicit `waitForTimeout`.
4. **Isolation** -- Each test must be independent.
5. **Readability** -- Tests are documentation.

## Project Structure

```
tests/
  e2e/
    auth/
    dashboard/
    checkout/
  fixtures/
  pages/
    login.page.ts
    dashboard.page.ts
    base.page.ts
  utils/
playwright.config.ts
```

## Page Object Model

### Base Page Class
```typescript
import { Page, Locator } from '@playwright/test';
export abstract class BasePage {
  readonly page: Page;
  constructor(page: Page) { this.page = page; }
  async navigate(path: string): Promise<void> { await this.page.goto(path); }
  async waitForPageLoad(): Promise<void> { await this.page.waitForLoadState('networkidle'); }
}
```

### Concrete Page Class
```typescript
import { Page, Locator, expect } from '@playwright/test';
import { BasePage } from './base.page';
export class LoginPage extends BasePage {
  readonly emailInput: Locator;
  readonly passwordInput: Locator;
  readonly submitButton: Locator;
  constructor(page: Page) {
    super(page);
    this.emailInput = page.getByLabel('Email');
    this.passwordInput = page.getByLabel('Password');
    this.submitButton = page.getByRole('button', { name: 'Sign in' });
  }
  async goto(): Promise<void> { await this.navigate('/login'); }
  async login(email: string, password: string): Promise<void> {
    await this.emailInput.fill(email);
    await this.passwordInput.fill(password);
    await this.submitButton.click();
  }
}
```

## Selectors -- Priority Order

1. **`getByRole`** -- Preferred. Matches accessibility tree.
2. **`getByLabel`** -- For form inputs with labels.
3. **`getByPlaceholder`** -- When no label exists.
4. **`getByText`** -- For non-interactive elements.
5. **`getByTestId`** -- When semantic selectors are not feasible.
6. **CSS/XPath** -- Last resort only.

## Assertions (Web-First, Auto-Retrying)
```typescript
await expect(locator).toBeVisible();
await expect(locator).toHaveText('Expected text');
await expect(page).toHaveURL('/expected-path');
await expect(page).toHaveScreenshot('homepage.png');
```

## Configuration
```typescript
export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  retries: process.env.CI ? 2 : 0,
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
  },
});
```

## Best Practices
1. Never use `page.waitForTimeout()`
2. Group tests with `test.describe`
3. Tag tests: `test('checkout @smoke', ...)`
4. Use soft assertions: `expect.soft(locator).toHaveText('expected')`
5. Parameterize with `for...of` and arrays
6. Clean up test data in `afterEach`
