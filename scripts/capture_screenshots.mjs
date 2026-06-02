import { createRequire } from "node:module";
import { mkdir } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const { chromium } = require("/Users/sauravkanegaonkar/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright");

const baseUrl = process.env.ARTIFACT_URL || "http://127.0.0.1:4299";
const imageDir = new URL("../docs/images/", import.meta.url);
const imagePath = (name) => fileURLToPath(new URL(name, imageDir));

await mkdir(imageDir, { recursive: true });

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({
  viewport: { width: 1440, height: 1050 },
  deviceScaleFactor: 1,
});
const consoleErrors = [];
page.on("console", (message) => {
  if (message.type() === "error") {
    consoleErrors.push(message.text());
  }
});

await page.goto(baseUrl, { waitUntil: "load", timeout: 15000 });
await page.waitForTimeout(700);
await page.screenshot({ path: imagePath("cockpit.png"), fullPage: false });

await page.getByRole("button", { name: "Tradeoffs" }).click();
await page.waitForTimeout(400);
await page.screenshot({ path: imagePath("tradeoffs.png"), fullPage: false });

await page.getByRole("button", { name: "Discovery" }).click();
await page.waitForTimeout(400);
await page.screenshot({ path: imagePath("discovery.png"), fullPage: false });

await page.getByRole("button", { name: "Evidence" }).click();
await page.waitForTimeout(400);
await page.screenshot({ path: imagePath("evidence.png"), fullPage: false });

const check = await page.evaluate(() => ({
  title: document.title,
  activeView: document.querySelector(".view.active")?.id,
  kpiCount: document.querySelectorAll(".kpi-card").length,
  hasLoadError: document.body.textContent.includes("Unable to load artifact data"),
}));

const mobile = await browser.newPage({
  viewport: { width: 390, height: 900 },
  deviceScaleFactor: 2,
});
await mobile.goto(baseUrl, { waitUntil: "load", timeout: 15000 });
await mobile.waitForTimeout(500);
const mobileCheck = await mobile.evaluate(() => ({
  width: window.innerWidth,
  scrollWidth: document.documentElement.scrollWidth,
  activeView: document.querySelector(".view.active")?.id,
  hasLoadError: document.body.textContent.includes("Unable to load artifact data"),
}));

await browser.close();
console.log(JSON.stringify({ desktop: check, mobile: mobileCheck, consoleErrors }, null, 2));
