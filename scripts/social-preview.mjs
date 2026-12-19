// Renders .github/assets/social-preview.svg to social-preview.png (1280 × 640) for GitHub's social preview and the site:
//   npx -y playwright@latest install chromium && node scripts/social-preview.mjs
import path from "node:path";
const { chromium } = await import("playwright").catch(() => import("@playwright/test"));
const dir = path.resolve(import.meta.dirname, "../.github/assets");
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
await page.goto(`file://${dir}/social-preview.svg`);
await page.screenshot({ path: `${dir}/social-preview.png` });
await browser.close();
console.log(`Wrote ${dir}/social-preview.png`);
