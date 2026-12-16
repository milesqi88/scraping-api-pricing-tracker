# Scraping API & AI Browser Pricing Tracker

[![Weekly Pricing Sync](https://github.com/milesqi88/scraping-api-pricing-tracker/actions/workflows/sync.yml/badge.svg)](https://github.com/milesqi88/scraping-api-pricing-tracker/actions/workflows/sync.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![mcptry](https://mcptry.com/badge/com.scrapeselect/scrapeselect)](https://mcptry.com/servers/com.scrapeselect/scrapeselect) ![Tracked](https://img.shields.io/badge/tracked-15%20providers%20%2F%2017%20products-2fe0c0)

An open, MIT-licensed benchmark tracking **15 web scraping APIs, web unlockers, and AI cloud browser providers (17 products)** — converted from credits, per-request, per-GB, browser-hour, compute-unit, and output-token pricing into **one comparable monthly USD cost**, alongside a transparent **Self-Hosted Playwright / Crawlee TCO baseline**.

Data is automatically synced every week from **[ScrapeSelect](https://scrapeselect.com)** (`ScrapeSelectBot` checks official pricing & billing documentation pages daily; changes are human-verified before publishing). Last verified: **2026-12-15** (cost engine `v0.3.0`).

> **Run your own workload (custom pages, JS %, anti-bot level, country, concurrency):** [https://scrapeselect.com/calculator](https://scrapeselect.com/calculator) · **Full verified price change log:** [https://scrapeselect.com/changes](https://scrapeselect.com/changes)

![500,000 pages/month scraping cost chart](charts/500k-monthly-cost.svg)

## 1. Monthly Cost at 100K, 500K & 2M Pages (20% JS Rendering)

Standard mixed workload: **20% JavaScript rendering, medium anti-bot protection (30% protected pages), US targeting, 40 concurrent requests, monthly billing.** Every figure selects the cheapest published plan (including overages/top-ups) that fits the workload.

| Product | Category | Billing | 100K pages/mo | 500K pages/mo | 2M pages/mo |
| --- | --- | --- | --- | --- | --- |
| [Jina AI Reader API](https://scrapeselect.com/products/jina/reader) | Scraping API | Output tokens | **$50** (1B Tokens Pack) | **$50** (1B Tokens Pack) | **$200** (1B Tokens Pack) |
| [Decodo Web Data API](https://scrapeselect.com/products/decodo/web-data-api) | Scraping API | Per successful req | **$99** ($99 Plan) | **$243** ($99 Plan) | **$744** ($499 Plan) |
| [ScrapingBee Web Scraping API](https://scrapeselect.com/products/scrapingbee/web-scraping-api) | Scraping API | Credits | **$99** (Startup) | **$249** (Business) | **$999** (Enterprise 14) |
| [Zyte API](https://scrapeselect.com/products/zyte/zyte-api) | Scraping API | Per successful req | **$100** ($100 monthly commitment) | **$339** ($200 monthly commitment) | **$1,074** ($500 monthly commitment) |
| [Firecrawl API](https://scrapeselect.com/products/firecrawl/api) | Scraping API | Credits | **$399** (Growth) | **$399** (Growth) | **$1,749** (Scale) |
| [ScraperAPI](https://scrapeselect.com/products/scraperapi/scraping-api) | Scraping API | Credits | **$149** (Startup) | **$475** (Scaling) | **$1,975** (Advanced) |
| [Oxylabs Web API /Scrape](https://scrapeselect.com/products/oxylabs/web-scraper-api) | Scraping API | Per successful req | **$100** (Basic) | **$500** (Basic) | **$1,800** (Flexible) |
| [Scrapfly Web Scraping API](https://scrapeselect.com/products/scrapfly/web-scraping-api) | Scraping API | Credits | **$250** (Startup) | **$500** (Enterprise) | N/A |
| [Bright Data Web Unlocker API](https://scrapeselect.com/products/bright-data/web-unlocker) | Web Unlocker | Per successful req | **$150** (Pay as you go) | **$651** (Scale $499) | **$1,999** (Scale $1,999) |
| [Apify Platform](https://scrapeselect.com/products/apify/platform) | Platform | Compute units | **$163** (Starter) | **$739** (Scale) | **$2,682** (Business) |
| [ZenRows Fetch (Universal Scraper API)](https://scrapeselect.com/products/zenrows/fetch) | Scraping API | Credits | **$251** (Growth G1) | **$749** (Scale S2) | **$1,999** (Scale S4) |
| [Oxylabs Web Unblocker](https://scrapeselect.com/products/oxylabs/web-unblocker) | Web Unlocker | Per GB | **$288** (Basic) | **$1,152** (Flexible) | **$4,608** (Flexible) |
| [Steel Browser API](https://scrapeselect.com/products/steel/browser-api) | Cloud Browser | Browser time | **$406** (Scale) | **$1,431** (Scale) | **$5,273** (Scale) |
| [Browserbase Cloud Browsers](https://scrapeselect.com/products/browserbase/cloud-browsers) | Cloud Browser | Browser time | **$436** (Startup) | **$2,084** (Startup) | **$8,338** (Startup) |
| [Hyperbrowser Cloud Browsers & Web API](https://scrapeselect.com/products/hyperbrowser/platform) | Cloud Browser | Browser time | **$417** (Scale) | **$2,085** (Scale) | **$8,339** (Scale) |
| [Browserless Cloud (BaaS, BrowserQL, REST APIs)](https://scrapeselect.com/products/browserless/browser-cloud) | Cloud Browser | Browser time | **$500** (Scale) | **$2,298** (Scale) | **$9,944** (Scale) |
| [Bright Data Browser API (Scraping Browser)](https://scrapeselect.com/products/bright-data/scraping-browser) | Cloud Browser | Per GB | **$905** (Scale $499) | **$3,230** (Scale $1,999) | **$12,907** (Scale $1,999) |
| **Self-hosted Playwright / Crawlee (Infra only)** | DIY Baseline | VPS + Proxy + CAPTCHA | **$343** | **$1,427** | **$5,491** |
| **Self-hosted Playwright / Crawlee (All-in TCO)** | DIY Baseline | Infra + 8h/mo maint @ $75/hr | **$943** | **$2,027** | **$6,091** |

*Note: Jina AI Reader bills strictly per output token (~2,000 tokens/page assumed) and does not document dedicated anti-bot/residential proxy unblocking — it excels on open docs/LLM grounding, while protected targets require an anti-bot API or unlocker. Compare any two providers head-to-head (e.g. [Jina AI vs Firecrawl](https://scrapeselect.com/compare/jina-vs-firecrawl), [Browserbase vs Steel](https://scrapeselect.com/compare/browserbase-vs-steel), [Decodo vs Oxylabs](https://scrapeselect.com/compare/decodo-vs-oxylabs), [Firecrawl vs ScrapingBee](https://scrapeselect.com/compare/firecrawl-vs-scrapingbee)) at [https://scrapeselect.com/compare](https://scrapeselect.com/compare).*

## 2. 100% JavaScript Rendering (500K Pages/mo)

Same 500K workload, but **every page requires a real headless browser (100% JS)** — comparing managed APIs against AI cloud browser providers (Browserbase, Steel, Hyperbrowser, Browserless, Bright Data Scraping Browser):

| Product | Category | Expected / mo | Low – High Range | Cost / 1K pages | Plan |
| --- | --- | --- | --- | --- | --- |
| [Jina AI Reader API](https://scrapeselect.com/products/jina/reader) | Scraping API | **$50** | $50 – $50 | $0.10 | 1B Tokens Pack |
| [Decodo Web Data API](https://scrapeselect.com/products/decodo/web-data-api) | Scraping API | **$342** | $320 – $376 | $0.69 | $249 Plan |
| [Firecrawl API](https://scrapeselect.com/products/firecrawl/api) | Scraping API | **$399** | $399 – $399 | $0.80 | Growth |
| [ScrapingBee Web Scraping API](https://scrapeselect.com/products/scrapingbee/web-scraping-api) | Scraping API | **$599** | $599 – $599 | $1.20 | Business + |
| [Scrapfly Web Scraping API](https://scrapeselect.com/products/scrapfly/web-scraping-api) | Scraping API | **$632** | $500 – — | $1.26 | Enterprise |
| [Oxylabs Web API /Scrape](https://scrapeselect.com/products/oxylabs/web-scraper-api) | Scraping API | **$650** | $650 – $650 | $1.30 | Flexible |
| [Bright Data Web Unlocker API](https://scrapeselect.com/products/bright-data/web-unlocker) | Web Unlocker | **$651** | $651 – $651 | $1.30 | Scale $499 |
| [Zyte API](https://scrapeselect.com/products/zyte/zyte-api) | Scraping API | **$960** | $500 – $1,920 | $1.92 | $500 monthly commitment |
| [ScraperAPI](https://scrapeselect.com/products/scraperapi/scraping-api) | Scraping API | **$975** | $975 – $1,975 | $1.95 | Professional |
| [ZenRows Fetch (Universal Scraper API)](https://scrapeselect.com/products/zenrows/fetch) | Scraping API | **$999** | $999 – $999 | $2.00 | Scale S3 |
| [Steel Browser API](https://scrapeselect.com/products/steel/browser-api) | Cloud Browser | **$1,431** | $1,007 – $2,117 | $2.86 | Scale |
| [Apify Platform](https://scrapeselect.com/products/apify/platform) | Platform | **$1,774** | $1,268 – $2,591 | $3.55 | Business |
| [Browserbase Cloud Browsers](https://scrapeselect.com/products/browserbase/cloud-browsers) | Cloud Browser | **$2,084** | $1,379 – $3,225 | $4.17 | Startup |
| [Hyperbrowser Cloud Browsers & Web API](https://scrapeselect.com/products/hyperbrowser/platform) | Cloud Browser | **$2,085** | $1,380 – $3,226 | $4.17 | Scale |
| [Browserless Cloud (BaaS, BrowserQL, REST APIs)](https://scrapeselect.com/products/browserless/browser-cloud) | Cloud Browser | **$2,298** | $1,637 – $3,364 | $4.60 | Scale |
| [Oxylabs Web Unblocker](https://scrapeselect.com/products/oxylabs/web-unblocker) | Web Unlocker | **$2,880** | $2,880 – $2,880 | $5.76 | Flexible |
| [Bright Data Browser API (Scraping Browser)](https://scrapeselect.com/products/bright-data/scraping-browser) | Cloud Browser | **$3,230** | $3,097 – $3,413 | $6.46 | Scale $1,999 |
| **Self-hosted Playwright (Infra only)** | DIY Baseline | **$3,530** | $1,996 – $6,008 | $7.06 | 10 nodes + 645 GB |
| **Self-hosted Playwright (All-in TCO)** | DIY Baseline | **$4,130** | $2,296 – $7,208 | $8.26 | incl. 8.0h/mo maint |

## 3. Verified Price & Billing Terms Changelog

Real pricing, credit-rollover, and plan-structure changes detected from official vendor pages and confirmed by human review ([full log + RSS + email alerts](https://scrapeselect.com/changes)):

| Date | Provider | Type | Verified Change |
| --- | --- | --- | --- |
| 2026-11-06 | Oxylabs · Web Unblocker | `Price` | [Starter monthly price: $30 → $15](https://scrapeselect.com/changes/13ac478a-d76c-4908-87c9-4bf184c19ae4) |
| 2026-11-06 | Oxylabs · Web Unblocker | `Allowance` | [Starter included traffic: 4.1667 GB → 2.0833 GB](https://scrapeselect.com/changes/d2195941-657f-4789-b458-b614f33d5ded) |
| 2026-11-06 | Oxylabs · Web API /Scrape | `Price` | [Starter monthly price: $30 → $15](https://scrapeselect.com/changes/dcd2a9f4-9eff-4be1-b48d-5ca67722283c) |
| 2026-11-06 | Oxylabs · Web API /Scrape | `Allowance` | [Starter included credit: $30 → $15](https://scrapeselect.com/changes/dcfb80ed-65ec-46a4-a331-762919bb10bc) |
| 2026-10-28 | ScrapingBee · Web Scraping API | `Plans added` | [ScrapingBee added five fixed-price Enterprise plans, from 14M to 120M credits.](https://scrapeselect.com/changes/65d60f98-4172-4bad-bbe4-56b4b67142a2) |
| 2026-10-20 | Zyte · Zyte API | `Price` | [Zyte API screenshots now cost $1.34 per 1,000 before volume discounts (was $2.00 per 1,000).](https://scrapeselect.com/changes/046afa36-10e3-4bf9-afd4-f56fe14c7be5) |
| 2026-10-20 | Bright Data · Web Unlocker API | `Terms` | [Bright Data's Web Unlocker docs describe premium-domain pricing again: a higher, unpublished rate for a quarterly list of hard sites, when Premium Domains is enabled on the zone. The docs had marked it deprecated on 20 May 2026.](https://scrapeselect.com/changes/62cf6c4f-f3b1-42f1-88df-24f7f1558ede) |
| 2026-10-08 | Oxylabs · Web API /Scrape | `Plans changed` | [Oxylabs moved every product to one subscription. Web Scraper API, now Web API /Scrape, replaced Micro $49, Starter $99 and Business $999 with Starter $30, Basic $100 and Flexible $500, each a dollar budget spent at its own rates.](https://scrapeselect.com/changes/536c30d7-6f84-41d3-97f5-95a8d6489f24) |
| 2026-10-08 | Oxylabs · Web Unblocker | `Plans changed` | [Oxylabs moved every product to one subscription. Web Unblocker replaced Micro $75 (8 GB) through Corporate $3,500 (700 GB) with Starter $30, Basic $100 and Flexible $500 at $7.20, $6.00 and $4.80 per GB.](https://scrapeselect.com/changes/fc8f7779-96c5-4cbb-8426-7ec63e826afc) |
| 2026-10-03 | ZenRows · Fetch (Universal Scraper API) | `New plan` | [ZenRows added Scale S4 ($1,999/month, 28M credits, 300 concurrent) and Scale S5 ($2,999/month, 45M credits, 400 concurrent). Custom Enterprise plans now start above 45M credits.](https://scrapeselect.com/changes/68fc7af8-c114-4eeb-9878-1b41b037dafe) |
| 2026-10-03 | ZenRows · Fetch (Universal Scraper API) | `Terms` | [ZenRows plan credits no longer roll over: unused plan credits expire at renewal, and only top-up credits carry into the next period, once. Up to 10 top-ups per billing period (was 4).](https://scrapeselect.com/changes/cac18957-ce07-4c4e-ac58-4eaacdafb677) |
| 2026-10-03 | ZenRows · Fetch (Universal Scraper API) | `Price` | [ZenRows annual-billing prices rose by $1 to $4 a month on nine plans (for example Scale S3 from $829 to $833 a month). Monthly prices are unchanged.](https://scrapeselect.com/changes/e05fb9a6-0492-4833-a04f-0545ee5707a2) |

## 4. Machine-Readable Datasets (MIT)

Every weekly sync updates four ready-to-use files in [`data/`](data/):

- [`data/benchmarks.json`](data/benchmarks.json) — Full low/expected/high monthly estimates + self-hosted Playwright TCO baseline for 100K, 500K, 2M (20% JS) and 500K (100% JS).
- [`data/benchmarks-500k.csv`](data/benchmarks-500k.csv) — Flat CSV for quick spreadsheet/Python analysis.
- [`data/providers.json`](data/providers.json) — All 15 providers, 17 products, starting prices, free-tier flags, and freshness metadata.
- [`data/changes.json`](data/changes.json) — Structured verified pricing & billing-terms changelog with source URLs.

## 5. Query Live via MCP (Claude Code / Cursor / Windsurf)

ScrapeSelect is listed in the official MCP Registry as `com.scrapeselect/scrapeselect` (`https://scrapeselect.com/mcp`, read-only, no API key required):

```bash
# Claude Code one-liner
claude mcp add --transport http scrapeselect https://scrapeselect.com/mcp
```

```json
{
  "mcpServers": {
    "scrapeselect": {
      "url": "https://scrapeselect.com/mcp"
    }
  }
}
```

Or call the REST API directly (no signup):

```bash
curl -s https://scrapeselect.com/api/v1/providers | jq '.providers | length'
```

## Methodology & Independence

- Every rate in this dataset cites a verbatim official vendor URL and verification date ([methodology](https://scrapeselect.com/methodology)).
- Estimates use published list prices (excluding temporary promos and taxes) and never fabricate missing tiers.
- Editorial independence: affiliate links on ScrapeSelect never affect cost estimates or recommendation rankings ([disclosure](https://scrapeselect.com/disclosure)).
- Spot a vendor pricing change or mismatch? Open an issue here or email `hello@scrapeselect.com`.
