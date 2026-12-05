import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("enterprise shell stays within the viewport from narrow phones through desktop", async ({ page }) => {
  await page.goto("/workspace");
  for (const width of [320, 360, 390, 768, 1024, 1280, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    const dimensions = await page.evaluate(() => ({
      viewport: document.documentElement.clientWidth,
      document: document.documentElement.scrollWidth,
      body: document.body.scrollWidth,
    }));
    expect(dimensions.document, `document overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
    expect(dimensions.body, `body overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
  }
});

test("component lab contains wide table scrolling without document overflow", async ({ page }) => {
  await page.goto("/components");
  for (const width of [320, 360, 390, 768, 1024, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    const dimensions = await page.evaluate(() => ({
      viewport: document.documentElement.clientWidth,
      document: document.documentElement.scrollWidth,
      body: document.body.scrollWidth,
    }));
    expect(dimensions.document, `component lab document overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
    expect(dimensions.body, `component lab body overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
  }
  await page.setViewportSize({ width: 390, height: 844 });
  const table = page.locator(".udi-table-wrap").first();
  const dimensions = await table.evaluate((element) => ({ client: element.clientWidth, scroll: element.scrollWidth }));
  expect(dimensions.scroll).toBeGreaterThan(dimensions.client);
});

test("workspace dark high-contrast settings have no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/workspace/settings");
  await page.getByLabel("Theme").selectOption("dark");
  await page.getByLabel("High contrast").check();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
  await expect(page.locator("html")).toHaveAttribute("data-contrast", "high");
  const results = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(results.violations).toEqual([]);
});

test("mobile app-shell menu trigger includes its visible label in its accessible name", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/workspace");
  await expect(page.getByRole("button", { name: "Menu, open navigation" })).toBeVisible();
  const results = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(results.violations).toEqual([]);
});

test("mobile navigation dialog has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/workspace");
  await page.getByRole("button", { name: "Menu, open navigation" }).click();
  await expect(page.getByRole("dialog", { name: "Navigation" })).toBeVisible();
  const results = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(results.violations).toEqual([]);
});


test("wide data tables remain keyboard-scrollable on narrow screens", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/workspace");
  const tableRegion = page.getByRole("region", { name: "Scrollable table: Current project status" });
  await expect(tableRegion.getByText("Scroll horizontally to view all columns")).toBeVisible();
  await tableRegion.focus();
  await expect(tableRegion).toBeFocused();
  const before = await tableRegion.evaluate((element) => ({ client: element.clientWidth, scroll: element.scrollWidth, left: element.scrollLeft }));
  expect(before.scroll).toBeGreaterThan(before.client);
  await page.keyboard.press("ArrowRight");
  const after = await tableRegion.evaluate((element) => element.scrollLeft);
  expect(after).toBeGreaterThan(before.left);
});
