#!/usr/bin/env node
/**
 * Browser-based UI/UX structure and accessibility audit.
 * Run from a project that has @playwright/test and @axe-core/playwright installed.
 * This is a diagnostic snapshot, not a usability study or WCAG certification.
 */
import { createRequire } from "node:module";
import path from "node:path";
import fs from "node:fs/promises";

function parseArgs(argv) {
  const result = { urls: [], viewports: ["390x844", "768x1024", "1440x900"], out: "./udi-audit-output", axe: true };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--url") result.urls.push(argv[++i]);
    else if (arg === "--viewport") result.viewports = argv[++i].split(",");
    else if (arg === "--out") result.out = argv[++i];
    else if (arg === "--no-axe") result.axe = false;
    else if (arg === "--help" || arg === "-h") result.help = true;
    else throw new Error(`Unknown argument: ${arg}`);
  }
  return result;
}

const args = parseArgs(process.argv.slice(2));
if (args.help || args.urls.length === 0) {
  console.log(`UDI browser audit\n\nUsage: node ~/.config/udi/scripts/udi_browser_audit.mjs --url http://localhost:3000 [--url ...] [--viewport 390x844,768x1024,1440x900] [--out ./udi-audit-output] [--no-axe]\n\nRun from a project with @playwright/test and @axe-core/playwright installed. Screenshots and report.json are written to --out.`);
  process.exit(args.help ? 0 : 2);
}

const require = createRequire(path.join(process.cwd(), "package.json"));
let chromium;
let AxeBuilder;
try {
  ({ chromium } = require("@playwright/test"));
  if (args.axe) AxeBuilder = require("@axe-core/playwright").default;
} catch (error) {
  console.error("Missing project audit dependencies. Install @playwright/test and @axe-core/playwright in the target project.");
  console.error(error.message);
  process.exit(2);
}

const parseViewport = (value) => {
  const match = /^(\d{3,4})x(\d{3,4})$/.exec(value.trim());
  if (!match) throw new Error(`Invalid viewport '${value}'. Expected WIDTHxHEIGHT.`);
  return { width: Number(match[1]), height: Number(match[2]) };
};
const viewports = args.viewports.map(parseViewport);
const outputDir = path.resolve(process.cwd(), args.out);
await fs.mkdir(outputDir, { recursive: true });
const browser = await chromium.launch({ headless: true });
const report = {
  generatedAt: new Date().toISOString(),
  scope: "Rendered DOM, basic UX structure, responsive overflow and automated axe checks",
  limitations: [
    "Not a WCAG conformance certification.",
    "Does not measure task success, user comprehension, visual quality or conversion.",
    "Does not replace keyboard-only, screen-reader, zoom/reflow, touch or representative-user testing.",
    "Only supplied URLs and viewports were inspected; authentication and role-specific states may be absent."
  ],
  pages: []
};
let fatalCount = 0;

try {
  for (const url of args.urls) {
    for (const viewport of viewports) {
      const context = await browser.newContext({ viewport, deviceScaleFactor: 1 });
      const page = await context.newPage();
      const consoleErrors = [];
      const pageErrors = [];
      const failedRequests = [];
      const abortedRequests = [];
      const successfulResponses = [];
      page.on("console", (message) => { if (message.type() === "error") consoleErrors.push(message.text()); });
      page.on("pageerror", (error) => pageErrors.push(error.message));
      page.on("response", (response) => { if (response.status() < 400) successfulResponses.push({ url: response.url(), status: response.status() }); });
      page.on("requestfailed", (request) => {
        const failure = { url: request.url(), error: request.failure()?.errorText ?? "unknown" };
        if (failure.error.includes("ERR_ABORTED")) abortedRequests.push(failure);
        else failedRequests.push(failure);
      });
      let navigationError = null;
      let settleWarning = null;
      try {
        await page.goto(url, { waitUntil: "networkidle", timeout: 45000 });
        await page.evaluate(() => document.fonts?.ready);
        // Allow hydration effects to start data requests, then wait for those requests to settle.
        await page.waitForTimeout(250);
        try { await page.waitForLoadState("networkidle", { timeout: 10000 }); }
        catch (error) { settleWarning = `Network did not become idle: ${error.message}`; }
      } catch (error) {
        navigationError = error.message;
      }

      const dom = navigationError ? null : await page.evaluate(() => {
        const text = (element) => (element.innerText || element.textContent || "").replace(/\s+/g, " ").trim();
        const labelFor = (element) => {
          const id = element.id;
          const explicit = id ? [...document.querySelectorAll(`label[for="${CSS.escape(id)}"]`)].map(text).join(" ") : "";
          const wrapping = element.closest("label");
          const labelledBy = (element.getAttribute("aria-labelledby") || "").split(/\s+/).filter(Boolean).map((ref) => document.getElementById(ref)).filter(Boolean).map(text).join(" ");
          return element.getAttribute("aria-label") || labelledBy || explicit || (wrapping ? text(wrapping) : "");
        };
        const nameOf = (element) => labelFor(element) || element.getAttribute("title") || text(element) || element.querySelector("img[alt]")?.getAttribute("alt") || "";
        const controls = [...document.querySelectorAll("input:not([type=hidden]):not([type=submit]):not([type=button]):not([type=reset]), select, textarea")];
        const buttons = [...document.querySelectorAll("button,[role=button]")];
        const links = [...document.querySelectorAll("a")];
        const images = [...document.querySelectorAll("img")];
        const headings = [...document.querySelectorAll("h1,h2,h3,h4,h5,h6")].map((el) => ({ level: Number(el.tagName.slice(1)), text: text(el) }));
        const main = document.querySelectorAll("main,[role=main]").length;
        const width = document.documentElement.clientWidth;
        const scrollWidth = Math.max(document.documentElement.scrollWidth, document.body?.scrollWidth || 0);
        return {
          title: document.title,
          lang: document.documentElement.lang || null,
          h1Count: document.querySelectorAll("h1").length,
          headings,
          landmarks: { main, nav: document.querySelectorAll("nav,[role=navigation]").length, header: document.querySelectorAll("header,[role=banner]").length, footer: document.querySelectorAll("footer,[role=contentinfo]").length },
          dimensions: { viewportWidth: width, documentScrollWidth: scrollWidth, horizontalOverflow: scrollWidth > width + 1 },
          links: { total: links.length, missingHref: links.filter((el) => !el.getAttribute("href")?.trim()).length, missingName: links.filter((el) => !nameOf(el)).length },
          buttons: { total: buttons.length, missingName: buttons.filter((el) => !nameOf(el)).length },
          formControls: { total: controls.length, missingLabel: controls.filter((el) => !labelFor(el)).length },
          images: { total: images.length, missingAlt: images.filter((el) => !el.hasAttribute("alt")).length },
          focusableCount: document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])').length,
          overflowOffenders: [...document.querySelectorAll("body *")].map((el) => {
            const rect = el.getBoundingClientRect();
            const style = getComputedStyle(el);
            let clippedByAncestor = false;
            for (let parent = el.parentElement; parent && parent !== document.body; parent = parent.parentElement) {
              const parentStyle = getComputedStyle(parent);
              const parentRect = parent.getBoundingClientRect();
              if (["auto", "scroll", "hidden", "clip"].includes(parentStyle.overflowX) && rect.right > parentRect.right + 1) { clippedByAncestor = true; break; }
            }
            return { tag: el.tagName.toLowerCase(), id: el.id || null, className: typeof el.className === "string" ? el.className.slice(0, 120) : null, left: Math.round(rect.left), right: Math.round(rect.right), width: Math.round(rect.width), scrollWidth: el.scrollWidth, clientWidth: el.clientWidth, overflowX: style.overflowX, clippedByAncestor };
          }).filter((el) => el.right > window.innerWidth + 1 && el.width > 0 && !el.clippedByAncestor).sort((a, b) => b.right - a.right).slice(0, 12)
        };
      });

      let axe = null;
      if (args.axe && !navigationError) {
        try {
          const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
          axe = { violations: results.violations.map((v) => ({ id: v.id, impact: v.impact, help: v.help, helpUrl: v.helpUrl, nodes: v.nodes.slice(0, 8).map((n) => ({ target: n.target, summary: n.failureSummary })) })), passes: results.passes.length, incomplete: results.incomplete.length };
        } catch (error) {
          axe = { error: error.message };
        }
      }

      const safeHost = new URL(url).host.replace(/[^a-z0-9.-]/gi, "_");
      const route = new URL(url).pathname.replace(/[^a-z0-9]+/gi, "-").replace(/^-|-$/g, "") || "home";
      const imagePath = path.join(outputDir, `${safeHost}-${route}-${viewport.width}x${viewport.height}.png`);
      if (!navigationError) await page.screenshot({ path: imagePath, fullPage: true, animations: "disabled" });
      const structuralIssues = [];
      if (dom && !dom.lang) structuralIssues.push("Missing document language.");
      if (dom && !dom.title) structuralIssues.push("Missing document title.");
      if (dom && dom.landmarks.main === 0) structuralIssues.push("No main landmark found.");
      if (dom && dom.buttons.missingName) structuralIssues.push(`${dom.buttons.missingName} button(s) have no accessible name.`);
      if (dom && dom.links.missingName) structuralIssues.push(`${dom.links.missingName} link(s) have no accessible name.`);
      if (dom && dom.formControls.missingLabel) structuralIssues.push(`${dom.formControls.missingLabel} form control(s) may lack a programmatic label.`);
      if (dom && dom.images.missingAlt) structuralIssues.push(`${dom.images.missingAlt} image(s) lack an alt attribute.`);
      const unresolvedAborts = abortedRequests.filter((item) => !successfulResponses.some((response) => response.url === item.url));
      const pageReport = { url, viewport, screenshot: navigationError ? null : imagePath, navigationError, settleWarning, dom, structuralIssues, axe, consoleErrors, pageErrors, failedRequests, abortedRequests, successfulResponses, unresolvedAborts };
      report.pages.push(pageReport);
      const axeCritical = axe?.violations?.filter((v) => v.impact === "critical" || v.impact === "serious").length ?? 0;
      if (navigationError || dom?.dimensions.horizontalOverflow || pageErrors.length || axeCritical || axe?.error || structuralIssues.length || failedRequests.length || unresolvedAborts.length) fatalCount++;
      const axeStatus = axe?.error ? "error" : (axe?.violations?.length ?? "not-run");
      console.log(`${navigationError ? "FAIL" : settleWarning ? "WARN" : "CHECK"} ${url} @ ${viewport.width}x${viewport.height} | overflow=${dom?.dimensions.horizontalOverflow ?? "n/a"} | axe=${axeStatus} | structural=${structuralIssues.length} | pageErrors=${pageErrors.length} | failed=${failedRequests.length} | aborted=${abortedRequests.length}`);
      await context.close();
    }
  }
} finally {
  await browser.close();
}

const reportPath = path.join(outputDir, "report.json");
await fs.writeFile(reportPath, JSON.stringify(report, null, 2) + "\n", "utf8");
console.log(`\nReport: ${reportPath}`);
console.log(`Screenshots: ${report.pages.filter((p) => p.screenshot).length}`);
console.log(`Pages with fatal findings: ${fatalCount}`);
console.log("Review warnings and limitations in report.json; a clean result is not proof of usability or WCAG conformance.");
process.exitCode = fatalCount > 0 ? 1 : 0;
