import { test, expect } from "@playwright/test";

async function prepareStableScreenshot(page: import("@playwright/test").Page) {
  await page.emulateMedia({ colorScheme: "light", reducedMotion: "reduce" });
  await page.addStyleTag({
    content: `*, *::before, *::after { animation: none !important; transition: none !important; caret-color: transparent !important; scroll-behavior: auto !important; } nextjs-portal { display: none !important; }`,
  });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => document.querySelectorAll("nextjs-portal").forEach((node) => node.remove()));
}

test("workspace dashboard desktop visual baseline", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.goto("/workspace");
  await prepareStableScreenshot(page);
  await expect(page).toHaveScreenshot("workspace-dashboard-desktop.png", {
    fullPage: false,
    animations: "disabled",
    caret: "hide",
    maxDiffPixelRatio: 0.03,
  });
});

test("workspace mobile dashboard visual baseline", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/workspace");
  await prepareStableScreenshot(page);
  await expect(page).toHaveScreenshot("workspace-dashboard-mobile.png", {
    fullPage: false,
    animations: "disabled",
    caret: "hide",
    maxDiffPixelRatio: 0.03,
  });
});

test("workspace mobile navigation visual baseline", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/workspace");
  await prepareStableScreenshot(page);
  const menuTrigger = page.getByRole("button", { name: "Menu, open navigation" });
  await menuTrigger.focus();
  await menuTrigger.press("Enter");
  const dialog = page.getByRole("dialog", { name: "Navigation" });
  await expect(dialog).toBeVisible();
  await expect(dialog.getByRole("navigation", { name: "Primary navigation" }).getByRole("link", { name: /Overview/ })).toBeFocused();
  await expect(page).toHaveScreenshot("workspace-mobile-navigation.png", {
    fullPage: false,
    animations: "disabled",
    caret: "hide",
    maxDiffPixelRatio: 0.015,
  });
});
