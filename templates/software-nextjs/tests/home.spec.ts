import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
test("homepage exposes the main task and useful navigation", async ({ page }) => {
  await page.goto("/");
  await expect(page).toHaveTitle(/UDI Software Starter/);
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Main navigation" })).toBeVisible();
  await expect(page.getByRole("link", { name: "Skip to content" })).toHaveAttribute("href", "#main");
  await expect(page.getByRole("navigation", { name: "Main navigation" }).getByRole("link", { name: "Workspace" })).toHaveAttribute("href", "/workspace");
});
test("primary navigation reaches the contact route", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("navigation").getByRole("link", { name: "Contact" }).click();
  await expect(page).toHaveURL(/\/contact$/);
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Define the problem");
});
test("mobile layout has no horizontal page overflow", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/");
  const dimensions = await page.evaluate(() => ({ viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth }));
  expect(dimensions.content).toBeLessThanOrEqual(dimensions.viewport);
});
test("homepage has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});


test("skip link receives keyboard focus first", async ({ page }) => {
  await page.goto("/");
  await page.keyboard.press("Tab");
  await expect(page.getByRole("link", { name: "Skip to content" })).toBeFocused();
});

test("contact page has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/contact");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});

test("unknown routes render a useful not-found page", async ({ page }) => {
  await page.goto("/this-route-does-not-exist");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("This page does not exist");
  await expect(page.getByRole("link", { name: "Go home" })).toHaveAttribute("href", "/");
});

test("component lab has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/components");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});

test("tabs support arrow-key navigation and selection", async ({ page }) => {
  await page.goto("/components");
  const overview = page.getByRole("tab", { name: "Overview" });
  const accessibility = page.getByRole("tab", { name: "Accessibility" });
  await overview.focus();
  await page.keyboard.press("ArrowRight");
  await expect(accessibility).toBeFocused();
  await expect(accessibility).toHaveAttribute("aria-selected", "true");
  await page.keyboard.press("End");
  await expect(page.getByRole("tab", { name: "Accessibility" })).toBeFocused();
});

test("dialog opens modally and closes with Escape", async ({ page }) => {
  await page.goto("/components");
  await page.getByRole("button", { name: "Open example dialog" }).click();
  const dialog = page.getByRole("dialog", { name: "Confirm workspace action" });
  await expect(dialog).toBeVisible();
  await expect(dialog).toHaveAttribute("open", "");
  await page.keyboard.press("Escape");
  await expect(dialog).not.toBeVisible();
});

test("data table exposes a caption, column headers and records", async ({ page }) => {
  await page.goto("/components");
  const table = page.getByRole("table", { name: "UDI component implementation status" });
  await expect(table.getByRole("columnheader")).toHaveCount(4);
  await expect(table.getByRole("row")).toHaveCount(3);
});


test("component stylesheet is loaded from the local UDI package", async ({ page }) => {
  await page.goto("/components");
  const tab = page.getByRole("tab", { name: "Overview" });
  const alert = page.getByRole("status").filter({ hasText: "Changes saved" });
  await expect(tab).toHaveCSS("border-block-end-width", "3px");
  await expect(alert).toHaveCSS("border-inline-start-width", "4px");
});


test("form controls expose labels, hints and native input semantics", async ({ page }) => {
  await page.goto("/components");
  await expect(page.getByLabel("Project status")).toBeVisible();
  await expect(page.getByLabel("Implementation notes")).toBeVisible();
  await expect(page.getByLabel("I have reviewed the accessibility checklist.")).toHaveAttribute("type", "checkbox");
  await expect(page.getByRole("progressbar", { name: "Implementation progress" })).toHaveAttribute("value", "68");
});

test("date and time fields expose native input types, values and constraints", async ({ page }) => {
  await page.goto("/components");
  const releaseDate = page.getByLabel("Release date");
  await expect(releaseDate).toHaveAttribute("type", "date");
  await expect(releaseDate).toHaveValue("2026-12-15");
  await expect(releaseDate).toHaveAttribute("min", "2026-01-01");
  const reviewTime = page.getByLabel("Review time");
  await expect(reviewTime).toHaveAttribute("type", "time");
  await expect(reviewTime).toHaveValue("14:30");
  await expect(reviewTime).toHaveAttribute("step", "900");
  await expect(page.getByLabel("Planning slot")).toHaveAttribute("type", "datetime-local");
});

test("breadcrumbs expose the current location in a labelled landmark", async ({ page }) => {
  await page.goto("/components");
  const breadcrumbs = page.getByRole("navigation", { name: "Breadcrumb" });
  await expect(breadcrumbs.getByRole("link", { name: "Home" })).toHaveAttribute("href", "/");
  await expect(breadcrumbs.getByText("Navigation patterns")).toHaveAttribute("aria-current", "page");
});

test("pagination changes page and disables boundary navigation", async ({ page }) => {
  await page.goto("/components");
  const pagination = page.getByRole("navigation", { name: "Pagination" });
  await expect(pagination.getByRole("button", { name: "Page 2" })).toHaveAttribute("aria-current", "page");
  await pagination.getByRole("button", { name: "Next" }).click();
  await expect(page.getByText("Page 3 of 12.")).toBeVisible();
  await expect(pagination.getByRole("button", { name: "Page 3" })).toHaveAttribute("aria-current", "page");
});


test("theme controls update semantic tokens and density", async ({ page }) => {
  await page.goto("/components");
  await page.getByLabel("Theme").selectOption("dark");
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
  await expect(page.locator("html")).toHaveCSS("color-scheme", "dark");
  const darkText = await page.locator("html").evaluate((element) => getComputedStyle(element).getPropertyValue("--udi-color-text").trim());
  expect(darkText).toBe("#f1f3ed");
  await page.getByLabel("Density").selectOption("compact");
  await expect(page.locator("html")).toHaveAttribute("data-density", "compact");
  await page.getByLabel("High contrast").check();
  await expect(page.locator("html")).toHaveAttribute("data-contrast", "high");
  const contrastText = await page.locator("html").evaluate((element) => getComputedStyle(element).getPropertyValue("--udi-color-text").trim());
  expect(["#ffffff", "#fff"]).toContain(contrastText);
});


test("system dark preference themes the full starter surface", async ({ page }) => {
  await page.emulateMedia({ colorScheme: "dark" });
  await page.goto("/");
  await expect(page.locator("html")).not.toHaveAttribute("data-theme");
  await expect(page.locator("body")).toHaveCSS("background-color", "rgb(32, 37, 32)");
  await expect(page.locator(".hero-art")).toHaveCSS("background-color", "rgb(32, 39, 32)");
});

test("appearance preferences persist after navigation", async ({ page }) => {
  await page.goto("/components");
  await page.getByLabel("Theme").selectOption("dark");
  await page.getByLabel("Density").selectOption("compact");
  await page.getByLabel("High contrast").check();
  await page.goto("/");
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
  await expect(page.locator("html")).toHaveAttribute("data-density", "compact");
  await expect(page.locator("html")).toHaveAttribute("data-contrast", "high");
});


test("dropdown menu supports keyboard navigation, disabled items and Escape", async ({ page }) => {
  await page.goto("/components");
  const trigger = page.getByRole("button", { name: "Project actions" });
  await trigger.focus();
  await page.keyboard.press("ArrowDown");
  const menu = page.getByRole("menu", { name: "Project actions options" });
  await expect(menu).toBeVisible();
  await expect(menu.getByRole("menuitem", { name: "Edit project" })).toBeFocused();
  await page.keyboard.press("ArrowDown");
  await expect(menu.getByRole("menuitem", { name: "Duplicate" })).toBeFocused();
  await page.keyboard.press("ArrowDown");
  await expect(menu.getByRole("menuitem", { name: "Edit project" })).toBeFocused();
  await page.keyboard.press("End");
  await expect(menu.getByRole("menuitem", { name: "Duplicate" })).toBeFocused();
  await expect(menu.getByRole("menuitem", { name: "Archive" })).toBeDisabled();
  await page.keyboard.press("Escape");
  await expect(menu).toBeHidden();
  await expect(trigger).toBeFocused();
});

test("dropdown menu closes on outside pointer interaction", async ({ page }) => {
  await page.goto("/components");
  await page.getByRole("button", { name: "Project actions" }).click();
  await expect(page.getByRole("menu")).toBeVisible();
  await page.getByRole("heading", { name: "Dropdown menu" }).click();
  await expect(page.getByRole("menu")).toBeHidden();
});

test("data table sorts rows in both directions with accessible sort state", async ({ page }) => {
  await page.goto("/components");
  const table = page.getByRole("table", { name: "UDI component implementation status" });
  const workItem = table.getByRole("button", { name: /Work item/ });
  await workItem.click();
  await expect(table.getByRole("columnheader", { name: /Work item/ })).toHaveAttribute("aria-sort", "ascending");
  await expect(table.getByRole("row").nth(1)).toContainText("Accessible primitives");
  await workItem.click();
  await expect(table.getByRole("columnheader", { name: /Work item/ })).toHaveAttribute("aria-sort", "descending");
  await expect(table.getByRole("row").nth(1)).toContainText("Visual regression");
});

test("data table search filters records and reports the result count", async ({ page }) => {
  // Wait for the App Router client components to hydrate before dispatching controlled input events.
  await page.goto("/components", { waitUntil: "networkidle" });
  const region = page.getByRole("region", { name: "UDI component implementation" });
  const search = region.getByRole("searchbox", { name: "Search records" });
  const table = page.getByRole("table", { name: "UDI component implementation status" });
  await search.fill("keyboard");
  await expect(table.getByRole("row")).toHaveCount(2);
  await expect(table.getByRole("row").nth(1)).toContainText("Keyboard interactions");
  await expect(page.getByText("Showing 1–1 of 1 records")).toBeVisible();
  await search.fill("does-not-exist");
  await expect(table.getByText("No matching records.")).toBeVisible();
  await expect(page.getByText("0 records")).toBeVisible();
});

test("data table supports per-column filters and clearing them", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  const table = page.getByRole("table", { name: "UDI component implementation status" });
  const statusFilter = page.getByRole("searchbox", { name: "Filter Status" });
  await statusFilter.fill("Ready");
  await expect(table.getByRole("row")).toHaveCount(2);
  await expect(table.getByRole("row").nth(1)).toContainText("Accessible primitives");
  await expect(page.getByText("Showing 1–1 of 1 records")).toBeVisible();
  await statusFilter.fill("missing-status");
  await expect(table.getByText("No matching records.")).toBeVisible();
  await statusFilter.fill("");
  await expect(table.getByRole("row")).toHaveCount(3);
});

test("data table page size changes visible rows and pagination", async ({ page }) => {
  await page.goto("/components");
  const table = page.getByRole("table", { name: "UDI component implementation status" });
  await expect(table.getByRole("row")).toHaveCount(3);
  await page.getByRole("region", { name: "UDI component implementation" }).getByLabel("Rows per page").selectOption("10");
  await expect(table.getByRole("row")).toHaveCount(4);
  await expect(page.getByText("Showing 1–3 of 3 records")).toBeVisible();
});


test("data table selects visible rows and performs a bulk action", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  const table = page.getByRole("table", { name: "UDI component implementation status" });
  const selectAll = page.getByRole("checkbox", { name: "Select all visible udi component implementation status" });
  await selectAll.check();
  await expect(page.getByText("2 selected")).toBeVisible();
  await page.getByRole("button", { name: "Mark reviewed" }).click();
  await expect(page.getByRole("status").filter({ hasText: "2 item(s) selected for review." })).toBeVisible();
  await selectAll.uncheck();
  await expect(page.getByText("2 selected")).toHaveCount(0);
  await expect(table.getByRole("row")).toHaveCount(3);
});

test("data table supports individual selection and clearing selection", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  await page.getByRole("checkbox", { name: "Select udi component implementation status row UDI-01" }).check();
  await expect(page.getByText("1 selected")).toBeVisible();
  await page.getByRole("button", { name: "Clear selection" }).click();
  await expect(page.getByText("1 selected")).toHaveCount(0);
});


test("form error summary receives focus and links to the invalid field", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Validate example form" }).click();
  const summary = page.getByRole("alert").filter({ has: page.getByRole("heading", { name: "There is a problem" }) });
  await expect(summary).toBeVisible();
  await expect(page.getByRole("heading", { name: "There is a problem" })).toBeFocused();
  await expect(page.getByText("Email address: Enter your email address.")).toBeVisible();
  await summary.getByRole("link", { name: /Email address/ }).click();
  await expect(page.locator("#contact-email")).toBeFocused();
  await expect(page.locator("#contact-email")).toHaveAttribute("aria-invalid", "true");
});

test("valid example form clears errors and reports local validation success", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  await page.locator("#contact-email").fill("person@example.com");
  await page.getByRole("button", { name: "Validate example form" }).click();
  await expect(page.getByRole("heading", { name: "There is a problem" })).toHaveCount(0);
  await expect(page.locator("#contact-email")).not.toHaveAttribute("aria-invalid", "true");
  await expect(page.getByRole("status").filter({ hasText: "passed client-side validation" })).toBeVisible();
});


test("server-driven data table delegates filtering sorting and pagination to its owner", async ({ page }) => {
  await page.goto("/components");
  const table = page.getByRole("table", { name: "Server-driven work items" });
  await expect(table.getByRole("row")).toHaveCount(3);
  await expect(table.getByRole("row").nth(1)).toContainText("Access review");
  await page.getByRole("navigation", { name: "Server-driven work items pages" }).getByRole("button", { name: "Next" }).click();
  await expect(table.getByRole("row").nth(1)).toContainText("Billing controls");
  await expect(page.getByText("Showing 3–4 of 5 records")).toBeVisible();
  const serverRegion = page.getByRole("region", { name: "Server-driven work items" });
  await serverRegion.getByLabel("Rows per page").selectOption("3");
  await expect(table.getByRole("row")).toHaveCount(4);
  await expect(page.getByText("Showing 1–3 of 5 records")).toBeVisible();
  await serverRegion.getByRole("searchbox", { name: "Search records" }).fill("customer");
  await expect(table.getByRole("row")).toHaveCount(2);
  await expect(table.getByRole("row").nth(1)).toContainText("Customer portal");
  await expect(page.getByText("Showing 1–1 of 1 records")).toBeVisible();
  await table.getByRole("button", { name: /Work item/ }).click();
  await expect(table.getByRole("columnheader", { name: /Work item/ })).toHaveAttribute("aria-sort", "ascending");
});


test("async query hook loads, retains cached data during refetch and switches query keys", async ({ page }) => {
  await page.goto("/components");
  await expect(page.getByText("Loading simulated service data…")).toBeVisible();
  await expect(page.getByText("Design intelligence API")).toBeVisible();
  await page.getByRole("button", { name: "Refetch current key" }).click();
  await expect(page.getByText("Refreshing cached data…")).toBeVisible();
  await expect(page.getByText("Design intelligence API")).toBeVisible();
  await page.getByRole("button", { name: "Run a new query" }).click();
  await expect(page.getByText("Loading simulated service data…")).toBeVisible();
  await expect(page.getByText("Design intelligence API")).toBeVisible();
});

test("command palette opens with shortcut, filters grouped commands and executes with Enter", async ({ page }) => {
  await page.goto("/components");
  await page.keyboard.press("Control+k");
  const dialog = page.getByRole("dialog", { name: "Command menu" });
  await expect(dialog).toBeVisible();
  const search = dialog.getByRole("combobox", { name: "Command menu" });
  await expect(search).toBeFocused();
  await search.fill("settings");
  const option = dialog.getByRole("option", { name: /Open settings/ });
  await expect(option).toBeVisible();
  await expect(dialog.getByRole("option")).toHaveCount(1);
  await page.keyboard.press("Enter");
  await expect(dialog).not.toBeVisible();
  await expect(page.getByRole("status").filter({ hasText: "Settings selected" })).toBeVisible();
});

test("command palette supports arrow navigation, disabled commands and Escape", async ({ page }) => {
  await page.goto("/components");
  await page.getByRole("button", { name: "Open command palette" }).click();
  const dialog = page.getByRole("dialog", { name: "Command menu" });
  const search = dialog.getByRole("combobox", { name: "Command menu" });
  await expect(dialog.getByRole("option")).toHaveCount(5);
  await expect(search).toHaveAttribute("aria-activedescendant", /udi-command/);
  await page.keyboard.press("ArrowDown");
  await page.keyboard.press("End");
  const disabled = dialog.getByRole("option", { name: /Export audit archive/ });
  await expect(disabled).toHaveAttribute("aria-disabled", "true");
  await page.keyboard.press("Enter");
  await expect(dialog).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(dialog).not.toBeVisible();
  await expect(page.getByRole("button", { name: "Open command palette" })).toBeFocused();
});

test("command palette reports empty search results and closes on backdrop click", async ({ page }) => {
  await page.goto("/components");
  await page.getByRole("button", { name: "Open command palette" }).click();
  const dialog = page.getByRole("dialog", { name: "Command menu" });
  await dialog.getByRole("combobox", { name: "Command menu" }).fill("no-such-action");
  await expect(dialog.getByRole("status")).toHaveText("No matching commands.");
  await page.mouse.click(0, 0);
  await expect(dialog).not.toBeVisible();
});


test("URL table state restores from query parameters after refresh", async ({ page }) => {
  await page.goto("/components?q=restored&page=2&pageSize=50&sort=name&direction=ascending");
  const values = page.locator("dd");
  await expect(values.nth(0)).toHaveText("restored");
  await expect(values.nth(1)).toHaveText("1");
  await expect(values.nth(2)).toHaveText("50");
  await expect(values.nth(3)).toHaveText("name · ascending");
  await page.reload();
  await expect(values.nth(0)).toHaveText("restored");
  await expect(values.nth(1)).toHaveText("1");
});

test("URL table state updates query parameters and supports browser Back and Forward", async ({ page }) => {
  await page.goto("/components?tenant=acme#table-state");
  const values = page.locator("dd");
  await page.getByRole("button", { name: "Set search" }).click();
  await expect(page).toHaveURL(/q=open(?:$|#)/);
  await expect(page).toHaveURL(/tenant=acme/);
  await expect(page).toHaveURL(/#table-state$/);
  await expect(values.nth(0)).toHaveText("open");
  await page.getByRole("button", { name: "Next page" }).click();
  await expect(page).toHaveURL(/page=2/);
  await expect(values.nth(1)).toHaveText("1");
  await page.goBack();
  await expect(page).not.toHaveURL(/page=2/);
  await expect(values.nth(1)).toHaveText("0");
  await page.goForward();
  await expect(page).toHaveURL(/page=2/);
  await expect(values.nth(1)).toHaveText("1");
});


test("advanced form validates fields, async checks workspace and submits with feedback", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  const name = page.getByLabel("Full name");
  const email = page.locator("#advanced-email");
  const workspace = page.getByLabel("Workspace name");
  await page.getByRole("button", { name: "Create demo workspace" }).click();
  await expect(page.getByText("Full name: Enter your name.")).toBeVisible();
  await expect(page.getByText("Email address: Enter a valid email address.")).toBeVisible();
  await expect(page.getByText("Demonstration acknowledgement: Confirm that you understand this is a demonstration.")).toBeVisible();
  await name.fill("Putta Prasad");
  await email.fill("person@example.com");
  await workspace.fill("admin");
  await workspace.blur();
  await expect(page.locator("#advanced-workspace-error")).toHaveText("This workspace name is reserved.");
  await workspace.fill("design-team");
  await workspace.blur();
  await expect(page.locator("#advanced-workspace-error")).toHaveCount(0);
  await page.getByLabel("I understand this is a local demonstration.").check();
  await page.getByRole("button", { name: "Create demo workspace" }).click();
  await expect(page.getByRole("status").filter({ hasText: "simulated submission succeeded" })).toBeVisible();
});


test("advanced form ignores stale asynchronous validation results after a field changes", async ({ page }) => {
  await page.goto("/components", { waitUntil: "networkidle" });
  const workspace = page.getByLabel("Workspace name");
  await workspace.fill("admin");
  await workspace.blur();
  await workspace.fill("design-team");
  await workspace.blur();
  await page.waitForTimeout(350);
  await expect(page.locator("#advanced-workspace-error")).toHaveCount(0);
});


test("enterprise workspace dashboard exposes navigation, metrics and useful work data", async ({ page }) => {
  await page.goto("/workspace");
  await expect(page.getByRole("heading", { name: "Workspace overview" })).toBeVisible();
  const navigation = page.getByRole("navigation", { name: "Primary navigation" });
  await expect(navigation.getByRole("link", { name: /Overview/ })).toHaveAttribute("aria-current", "page");
  await expect(navigation.getByRole("link", { name: /Projects/ })).toHaveAttribute("href", "/workspace/projects");
  await expect(page.getByRole("region", { name: "Workspace metrics" })).toBeVisible();
  await expect(page.getByRole("table", { name: "Current project status" })).toBeVisible();
  await expect(page.getByText(/sample data, not live business information/)).toBeVisible();
});

test("enterprise workspace section routes update the active navigation item", async ({ page }) => {
  await page.goto("/workspace/projects");
  await expect(page.getByRole("heading", { name: "Projects", level: 1 })).toBeVisible();
  const navigation = page.getByRole("navigation", { name: "Primary navigation" });
  await expect(navigation.getByRole("link", { name: /Projects/ })).toHaveAttribute("aria-current", "page");
  await expect(navigation.getByRole("link", { name: /Overview/ })).not.toHaveAttribute("aria-current", "page");
  await page.getByRole("link", { name: /Analytics/ }).click();
  await expect(page).toHaveURL(/\/workspace\/analytics$/);
  await expect(page.getByRole("heading", { name: "Analytics", level: 1 })).toBeVisible();
});

test("enterprise workspace mobile navigation opens as a modal and restores focus on Escape", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/workspace");
  const trigger = page.getByRole("button", { name: "Menu, open navigation" });
  await expect(trigger).toBeVisible();
  await trigger.click();
  const dialog = page.getByRole("dialog", { name: "Navigation" });
  await expect(dialog).toBeVisible();
  await expect(dialog.getByRole("navigation", { name: "Primary navigation" }).getByRole("link", { name: /Overview/ })).toBeFocused();
  await page.keyboard.press("Escape");
  await expect(dialog).not.toBeVisible();
  await expect(trigger).toBeFocused();
  await trigger.click();
  await dialog.getByRole("navigation", { name: "Primary navigation" }).getByRole("link", { name: /Projects/ }).click();
  await expect(page).toHaveURL(/\/workspace\/projects$/);
  await expect(dialog).not.toBeVisible();
  const dimensions = await page.evaluate(() => ({ viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth }));
  expect(dimensions.content).toBeLessThanOrEqual(dimensions.viewport);
});

test("enterprise workspace has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/workspace");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});


test("visual baseline: public landing page desktop", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.emulateMedia({ colorScheme: "light", reducedMotion: "reduce" });
  await page.goto("/", { waitUntil: "networkidle" });
  await page.addStyleTag({ content: "*, *::before, *::after { animation: none !important; transition: none !important; caret-color: transparent !important; scroll-behavior: auto !important; } nextjs-portal { display: none !important; }" });
  await page.evaluate(() => document.fonts.ready.then(() => true));
  await page.evaluate(() => document.querySelectorAll("nextjs-portal").forEach((node) => node.remove()));
  await page.waitForTimeout(150);
  await expect(page).toHaveScreenshot("landing-desktop.png", {
    fullPage: false,
    animations: "disabled",
    caret: "hide",
    maxDiffPixelRatio: 0.03,
  });
});


test("searchable combobox filters options and supports keyboard selection", async ({ page }) => {
  await page.goto("/components");
  const owner = page.getByRole("combobox", { name: "Project owner" });
  await owner.focus();
  await expect(owner).toHaveAttribute("aria-expanded", "true");
  await owner.fill("access");
  const listbox = page.getByRole("listbox", { name: "Project owner options" });
  await expect(listbox.getByRole("option")).toHaveCount(1);
  await expect(listbox.getByRole("option", { name: /Taylor Chen/ })).toBeVisible();
  await owner.press("ArrowDown");
  await owner.press("Enter");
  await expect(owner).toHaveValue("Taylor Chen");
  await expect(owner).toHaveAttribute("aria-expanded", "false");
});

test("searchable combobox announces empty results and closes with Escape", async ({ page }) => {
  await page.goto("/components");
  const owner = page.getByRole("combobox", { name: "Project owner" });
  await owner.focus();
  await expect(owner).toHaveAttribute("aria-expanded", "true");
  await owner.fill("no matching owner");
  await expect(page.getByText("No matching options.")).toBeVisible();
  await owner.press("Escape");
  await expect(owner).toHaveAttribute("aria-expanded", "false");
});


test("projects API paginates, filters and sorts using allowlisted fields", async ({ request }) => {
  const response = await request.get("/api/projects?page=1&pageSize=10&q=access&sort=name&direction=ascending");
  expect(response.ok()).toBeTruthy();
  const body = await response.json();
  expect(body.totalRowCount).toBe(1);
  expect(body.data[0].id).toBe("UDI-101");
  expect(body.page).toBe(1);
});

test("projects API rejects invalid paging, sort fields, oversized queries and unknown parameters", async ({ request }) => {
  for (const url of [
    "/api/projects?page=0",
    "/api/projects?pageSize=999",
    "/api/projects?sort=__proto__",
    `/api/projects?q=${"x".repeat(101)}`,
    "/api/projects?unexpected=true",
  ]) {
    const response = await request.get(url);
    expect(response.status(), url).toBe(400);
  }
});

test("API-backed table renders server results and searches through the route handler", async ({ page }) => {
  await page.goto("/components");
  const search = page.getByRole("textbox", { name: "Search projects" });
  await expect(page.getByRole("table", { name: "Projects from the example API" })).toBeVisible();
  await search.fill("billing");
  await expect(page.getByRole("row", { name: /UDI-102 Billing experience/ })).toBeVisible();
  await expect(page.getByRole("row", { name: /UDI-101 Accessible navigation/ })).toHaveCount(0);
});

test("multi-select supports keyboard selection, removal and selection limits", async ({ page }) => {
  await page.goto("/components");
  const input = page.getByRole("combobox", { name: "Project team" });
  const listbox = page.getByRole("listbox", { name: "Project team options" });
  await input.focus();
  await expect(listbox).toBeVisible();
  await expect(listbox).toHaveAttribute("aria-multiselectable", "true");
  await page.keyboard.press("ArrowDown");
  await page.keyboard.press("Enter");
  await expect(page.getByRole("button", { name: "Remove Alex Morgan" })).toBeVisible();
  await expect(listbox.getByRole("option", { name: /Alex Morgan/ })).toHaveAttribute("aria-selected", "true");
  await page.keyboard.press("Backspace");
  await expect(page.getByRole("button", { name: "Remove Alex Morgan" })).toHaveCount(0);
  await expect(page.getByRole("button", { name: "Remove Sam Rivera" })).toBeVisible();
  await page.getByRole("button", { name: "Remove Sam Rivera" }).click();
  await expect(page.getByRole("button", { name: "Remove Sam Rivera" })).toHaveCount(0);
  await input.fill("taylor");
  await expect(listbox.getByRole("option", { name: /Taylor Chen/ })).toBeVisible();
});

test("multi-select enforces max selection and filters options", async ({ page }) => {
  await page.goto("/components");
  const input = page.getByRole("combobox", { name: "Project team" });
  await input.fill("a");
  const listbox = page.getByRole("listbox", { name: "Project team options" });
  await expect(listbox.getByRole("option")).toHaveCount(4);
  await listbox.getByRole("option", { name: /Alex Morgan/ }).click();
  await listbox.getByRole("option", { name: /Jordan Lee/ }).click();
  await expect(page.getByText("3 of 3 selected")).toBeVisible();
  await expect(listbox.getByRole("option", { name: /Taylor Chen/ })).toHaveAttribute("aria-disabled", "true");
  await expect(page.getByRole("button", { name: "Remove Alex Morgan" })).toBeVisible();
});

test("multi-select has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/components");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});


test("hackathon template explains problem, solution, demo, build, impact and team", async ({ page }) => {
  await page.goto("/templates/hackathon");
  await expect(page).toHaveTitle(/Hackathon project page template/);
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Make the problem");
  for (const section of ["problem", "solution", "demo", "build", "impact", "team"]) await expect(page.locator(`#${section}`)).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Project sections" })).toBeVisible();
  await expect(page.getByRole("link", { name: "Explore the demo" })).toHaveAttribute("href", "#demo");
  await expect(page.getByText("NO DEMO MEDIA EMBEDDED IN THIS STARTER")).toBeVisible();
  await expect(page.locator('link[rel="canonical"]')).toHaveAttribute("href", /\/templates\/hackathon$/);
  const sitemap = await page.request.get("/sitemap.xml");
  expect(await sitemap.text()).toContain("/templates/hackathon");
});

test("hackathon template has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/templates/hackathon");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});

test("hackathon template has no horizontal overflow on mobile and tablet widths", async ({ page }) => {
  for (const width of [320, 360, 390, 768]) {
    await page.setViewportSize({ width, height: 844 }); await page.goto("/templates/hackathon");
    const dimensions = await page.evaluate(() => ({ viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth }));
    expect(dimensions.content, `overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
  }
});


test("documentation portal exposes searchable guides and useful navigation", async ({ page }) => {
  await page.goto("/docs");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("design rationale");
  await expect(page.getByRole("link", { name: /Getting started with UDI/ })).toHaveAttribute("href", "/docs/getting-started");
  await page.getByRole("searchbox", { name: "Search documentation" }).fill("Figma");
  await expect(page.getByRole("link", { name: /Design tokens and Figma workflow/ })).toBeVisible();
  await expect(page.getByText("1 guide found")).toBeVisible();
  await page.getByRole("searchbox", { name: "Search documentation" }).fill("caption");
  await expect(page.getByRole("link", { name: "Video and short-form production", exact: true })).toBeVisible();
  await page.getByRole("searchbox", { name: "Search documentation" }).fill("tenant isolation");
  await expect(page.getByRole("link", { name: "Secure application integrations", exact: true })).toBeVisible();
  await page.getByRole("searchbox", { name: "Search documentation" }).fill("no-such-guide");
  await expect(page.getByRole("heading", { name: "No matching guides" })).toBeVisible();
});

test("secure integration guide documents server-side authorization and tenant isolation", async ({ page }) => {
  await page.goto("/docs/secure-integrations");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Secure application integrations");
  await expect(page.getByRole("heading", { name: "Authorize every resource operation" })).toBeVisible();
  await expect(page.getByText(/changing an object ID must not expose another tenant/i)).toBeVisible();
  await expect(page.getByRole("heading", { name: "Test denied paths, not just success" })).toBeVisible();
});

test("documentation guide has a table of contents, sidebar and next-step navigation", async ({ page }) => {
  await page.goto("/docs/getting-started");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Getting started with UDI");
  await expect(page.getByRole("navigation", { name: "Guide navigation" }).getByRole("link", { name: "Getting started with UDI" })).toHaveAttribute("aria-current", "page");
  await expect(page.getByRole("link", { name: "Generate task-specific context" })).toHaveAttribute("href", "#section-4");
  await expect(page.getByRole("link", { name: "The product design workflow", exact: true })).toBeVisible();
});

test("documentation portal and guide fit narrow mobile viewports", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 780 });
  for (const path of ["/docs", "/docs/design-workflow", "/docs/secure-integrations"]) {
    await page.goto(path);
    const dimensions = await page.evaluate(() => ({ viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth }));
    expect(dimensions.content).toBeLessThanOrEqual(dimensions.viewport);
  }
});

test("documentation pages have no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/docs");
  const indexResults = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(indexResults.violations).toEqual([]);
  await page.goto("/docs/react-library");
  const guideResults = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(guideResults.violations).toEqual([]);
  await page.goto("/docs/secure-integrations");
  const securityGuideResults = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(securityGuideResults.violations).toEqual([]);
});

test("resources page documents AI tools, website elements and primary references", async ({ page }) => {
  await page.goto("/resources");
  await expect(page).toHaveTitle(/Design and build resources/);
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Choose the right tools");
  await expect(page.getByRole("heading", { name: "Use each AI for the job it does best." })).toBeVisible();
  await expect(page.getByRole("heading", { name: "What a useful website needs." })).toBeVisible();
  await expect(page.getByRole("link", { name: /Playwright/ })).toHaveAttribute("href", "https://playwright.dev/docs/intro");
  await expect(page.locator('link[rel="canonical"]')).toHaveAttribute("href", /\/resources$/);
  const sitemap = await page.request.get("/sitemap.xml");
  expect(await sitemap.text()).toContain("/resources");
});

test("resources page has no automatically detectable WCAG A/AA violations", async ({ page }) => {
  await page.goto("/resources");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});

test("resources page has no horizontal overflow on phone, tablet and desktop widths", async ({ page }) => {
  for (const width of [320, 360, 390, 768, 1024, 1440]) {
    await page.setViewportSize({ width, height: 844 });
    await page.goto("/resources");
    const dimensions = await page.evaluate(() => ({ viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth }));
    expect(dimensions.content, `overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
  }
});


test("academic mini-project template explains deliverables, workflow and integrity boundaries", async ({ page }) => {
  await page.goto("/templates/academic", { waitUntil: "networkidle" });
  await expect(page).toHaveTitle(/Academic mini-project starter/);
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Build the project");
  for (const section of ["deliverables", "workflow", "integrity"]) await expect(page.locator(`#${section}`)).toBeVisible();
  await expect(page.getByRole("link", { name: "Open all academic templates" })).toHaveAttribute("href", /templates\/academic-mini-project$/);
  const sitemap = await page.request.get("/sitemap.xml");
  expect(await sitemap.text()).toContain("/templates/academic");
  for (const width of [320, 390, 768, 1440]) {
    await page.setViewportSize({ width, height: 844 });
    const dimensions = await page.evaluate(() => ({ viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth }));
    expect(dimensions.content, `overflow at ${width}px`).toBeLessThanOrEqual(dimensions.viewport);
  }
});

test("visual baselines: component theme states and open dialog", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.emulateMedia({ colorScheme: "light", reducedMotion: "reduce" });
  await page.goto("/components", { waitUntil: "networkidle" });
  await page.addStyleTag({ content: "*, *::before, *::after { animation: none !important; transition: none !important; caret-color: transparent !important; scroll-behavior: auto !important; } nextjs-portal { display: none !important; }" });
  await page.evaluate(() => document.fonts.ready.then(() => true));
  await page.evaluate(() => document.querySelectorAll("nextjs-portal").forEach((node) => node.remove()));
  const themeSection = page.locator(".lab-section").filter({ hasText: "Theme, contrast and density" });
  await expect(themeSection).toHaveScreenshot("component-theme-light.png", { animations: "disabled", caret: "hide", maxDiffPixelRatio: 0.03 });
  await page.getByLabel("Theme").selectOption("dark");
  await page.getByLabel("High contrast").check();
  await expect(themeSection).toHaveScreenshot("component-theme-dark-high-contrast.png", { animations: "disabled", caret: "hide", maxDiffPixelRatio: 0.03 });
  const dialogSection = page.locator(".lab-section").filter({ hasText: "Dialog" });
  await dialogSection.getByRole("button", { name: "Open example dialog" }).click();
  await expect(page.getByRole("dialog", { name: "Confirm workspace action" })).toBeVisible();
  await expect(page.getByRole("dialog", { name: "Confirm workspace action" })).toHaveScreenshot("component-dialog-open.png", { animations: "disabled", caret: "hide", maxDiffPixelRatio: 0.03 });
});
