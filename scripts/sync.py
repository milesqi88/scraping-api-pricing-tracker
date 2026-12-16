#!/usr/bin/env python3
"""Sync verified scraping API & AI browser pricing data from ScrapeSelect.

Uses only the Python standard library so GitHub Actions runs cleanly with zero
third-party dependencies.
"""

from __future__ import annotations

import csv
import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

API_BASE = "https://scrapeselect.com/api/v1"
SITE_URL = "https://scrapeselect.com"
USER_AGENT = (
    "scraping-api-pricing-tracker/1.0 "
    "(+https://github.com/milesqi88/scraping-api-pricing-tracker)"
)

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
CHARTS_DIR = ROOT / "charts"

WORKLOADS: list[tuple[str, str, dict[str, Any]]] = [
    (
        "100k_20js",
        "100K pages/mo (20% JS, medium anti-bot, US, 40 concurrent)",
        {
            "successful_pages_per_month": 100_000,
            "javascript_ratio": 0.2,
            "anti_bot_level": "medium",
            "target_country": "US",
            "country_required": True,
            "peak_concurrency": 40,
            "monthly_billing_only": True,
        },
    ),
    (
        "500k_20js",
        "500K pages/mo (20% JS, medium anti-bot, US, 40 concurrent)",
        {
            "successful_pages_per_month": 500_000,
            "javascript_ratio": 0.2,
            "anti_bot_level": "medium",
            "target_country": "US",
            "country_required": True,
            "peak_concurrency": 40,
            "monthly_billing_only": True,
        },
    ),
    (
        "2m_20js",
        "2M pages/mo (20% JS, medium anti-bot, US, 40 concurrent)",
        {
            "successful_pages_per_month": 2_000_000,
            "javascript_ratio": 0.2,
            "anti_bot_level": "medium",
            "target_country": "US",
            "country_required": True,
            "peak_concurrency": 40,
            "monthly_billing_only": True,
        },
    ),
    (
        "500k_100js",
        "500K pages/mo (100% JS, medium anti-bot, US, 40 concurrent)",
        {
            "successful_pages_per_month": 500_000,
            "javascript_ratio": 1.0,
            "anti_bot_level": "medium",
            "target_country": "US",
            "country_required": True,
            "peak_concurrency": 40,
            "monthly_billing_only": True,
        },
    ),
]

BILLING_LABELS = {
    "per_request": "Per request",
    "per_successful_request": "Per successful req",
    "credit": "Credits",
    "bandwidth": "Per GB",
    "browser_time": "Browser time",
    "compute_unit": "Compute units",
    "token": "Output tokens",
    "hybrid": "Hybrid",
}

CATEGORY_LABELS = {
    "scraping_api": "Scraping API",
    "web_unlocker": "Web Unlocker",
    "browser_api": "Cloud Browser",
    "scraping_platform": "Platform",
}

CHANGE_LABELS = {
    "price_changed": "Price",
    "overage_changed": "Overage",
    "allowance_changed": "Allowance",
    "limit_changed": "Limit",
    "plan_added": "New plan",
    "plans_added": "Plans added",
    "plan_removed": "Plan removed",
    "plans_removed": "Plans removed",
    "plans_replaced": "Plans changed",
    "terms_changed": "Terms",
    "rate_added": "New rate",
}


def fetch_json(path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        data=data,
        headers=headers,
        method="POST" if data is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_usd(val: float | None) -> str:
    if val is None:
        return "—"
    if val >= 100 or float(val).is_integer():
        return f"${val:,.0f}"
    return f"${val:,.2f}"


def display_title(provider_name: str, product_name: str) -> str:
    if product_name.lower().startswith(provider_name.lower()):
        return product_name
    return f"{provider_name} {product_name}"


def short_date(iso: str | None) -> str:
    if not iso:
        return "—"
    return iso[:10]


def chart_label(provider_name: str, product_name: str) -> str:
    label = display_title(provider_name, product_name)
    for suffix in (
        " (BaaS, BrowserQL, REST APIs)",
        " (Universal Scraper API)",
        " (Scraping Browser)",
    ):
        if label.endswith(suffix):
            label = label[: -len(suffix)]
    if label == "Bright Data Browser API":
        return "Bright Data Scraping Browser"
    if label == "Hyperbrowser Cloud Browsers & Web API":
        return "Hyperbrowser Cloud Browsers"
    return label


def generate_500k_svg(est_500k: dict[str, Any], checked_date: str) -> str:
    """Render a clean, high-contrast dark SVG horizontal bar chart for 500K pages/mo."""
    rows: list[tuple[str, float, str, str]] = []
    for e in est_500k["estimates"]:
        if not e.get("feasible") or not e.get("expected"):
            continue
        label = chart_label(e["provider_name"], e["product_name"])
        cost = float(e["expected"]["monthly_cost_usd"])
        cat = e["category"]
        if cat == "browser_api":
            group = "browser"
        elif cat == "scraping_platform":
            group = "platform"
        else:
            group = "api"
        plan = e["expected"]["plan_name"]
        rows.append((label, cost, group, plan))

    sh = est_500k.get("self_hosted_baseline")
    if sh:
        rows.append(
            (
                "Self-hosted Playwright (infra only)",
                float(sh["expected"]["infra_monthly_usd"]),
                "diy_infra",
                f"{sh['expected']['worker_nodes']} nodes + {sh['expected']['proxy_gb']:.0f} GB proxy",
            )
        )
        rows.append(
            (
                "Self-hosted Playwright (all-in TCO)",
                float(sh["expected"]["total_monthly_usd"]),
                "diy_tco",
                f"incl. {sh['expected']['maintenance_hours']}h/mo maint @ $75/hr",
            )
        )

    rows.sort(key=lambda r: r[1])
    max_cost = max((r[1] for r in rows), default=1.0)

    width = 1200
    left_pad = 310
    right_pad = 260
    bar_max_w = width - left_pad - right_pad
    top_pad = 126
    row_h = 34
    height = top_pad + len(rows) * row_h + 74

    colors = {
        "api": "#2fe0c0",
        "platform": "#38bdf8",
        "browser": "#818cf8",
        "diy_infra": "#f59e0b",
        "diy_tco": "#fb7185",
    }

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        'aria-label="500,000 pages/month scraping cost across 17 products and self-hosted Playwright">',
        "  <defs>",
        '    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">',
        '      <stop offset="0%" stop-color="#08101b"/>',
        '      <stop offset="100%" stop-color="#0f1e33"/>',
        "    </linearGradient>",
        "  </defs>",
        f'  <rect width="{width}" height="{height}" rx="18" fill="url(#bg)"/>',
        '  <text x="40" y="48" fill="#f8fafc" font-family="system-ui,-apple-system,Segoe UI,sans-serif" '
        'font-size="26" font-weight="800">500,000 Pages / Month — Scraping API vs Cloud Browser vs DIY Playwright</text>',
        f'  <text x="40" y="76" fill="#94a3b8" font-family="system-ui,-apple-system,Segoe UI,sans-serif" '
        f'font-size="14">Workload: 20% JS rendering · medium anti-bot · US targeting · 40 concurrent · monthly billing · Verified {escape(checked_date)}</text>',
        # Legend
        '  <g font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="13" fill="#cbd5e1">',
        '    <rect x="40" y="94" width="12" height="12" rx="3" fill="#2fe0c0"/>'
        '<text x="58" y="105">Managed Scraping API / Unlocker</text>',
        '    <rect x="285" y="94" width="12" height="12" rx="3" fill="#818cf8"/>'
        '<text x="303" y="105">Cloud Browser</text>',
        '    <rect x="425" y="94" width="12" height="12" rx="3" fill="#38bdf8"/>'
        '<text x="443" y="105">Scraping Platform</text>',
        '    <rect x="585" y="94" width="12" height="12" rx="3" fill="#f59e0b"/>'
        '<text x="603" y="105">DIY Infra Only</text>',
        '    <rect x="720" y="94" width="12" height="12" rx="3" fill="#fb7185"/>'
        '<text x="738" y="105">DIY All-in TCO</text>',
        "  </g>",
    ]

    for idx, (label, cost, group, note) in enumerate(rows):
        y = top_pad + idx * row_h
        bar_w = max(4.0, (cost / max_cost) * bar_max_w)
        color = colors[group]
        is_diy = group.startswith("diy")
        text_fill = "#fef3c7" if is_diy else "#e2e8f0"
        font_weight = "700" if is_diy else "500"
        if idx % 2 == 1:
            parts.append(
                f'  <rect x="32" y="{y - 4}" width="{width - 64}" height="{row_h}" '
                'rx="6" fill="rgba(255,255,255,0.025)"/>'
            )
        parts.append(
            f'  <text x="{left_pad - 14}" y="{y + 18}" text-anchor="end" fill="{text_fill}" '
            f'font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="13.5" '
            f'font-weight="{font_weight}">{escape(label)}</text>'
        )
        parts.append(
            f'  <rect x="{left_pad}" y="{y + 4}" width="{bar_w:.1f}" height="20" '
            f'rx="5" fill="{color}" fill-opacity="0.92"/>'
        )
        parts.append(
            f'  <text x="{left_pad + bar_w + 10:.1f}" y="{y + 18}" fill="#f8fafc" '
            "font-family=\"'Cascadia Mono',Consolas,SFMono-Regular,Menlo,monospace\" font-size=\"13\" "
            f'font-weight="700">{escape(fmt_usd(cost))}/mo</text>'
        )
        parts.append(
            f'  <text x="{width - 40}" y="{y + 18}" text-anchor="end" fill="#64748b" '
            'font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="11.5">'
            f"{escape(note[:28])}</text>"
        )

    footer_y = height - 26
    parts.append(
        f'  <text x="40" y="{footer_y}" fill="#64748b" font-family="system-ui,-apple-system,Segoe UI,sans-serif" '
        'font-size="12.5">Source: ScrapeSelect (https://scrapeselect.com) · Independent, evidence-backed pricing tracker · MIT dataset</text>'
    )
    parts.append(
        f'  <text x="{width - 40}" y="{footer_y}" text-anchor="end" fill="#2fe0c0" '
        "font-family=\"'Cascadia Mono',Consolas,SFMono-Regular,Menlo,monospace\" font-size=\"12.5\">"
        "Engine v" + escape(est_500k.get("engine_version", "0.3.0")) + "</text>"
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_readme(
    providers_data: dict[str, Any],
    benchmarks: dict[str, dict[str, Any]],
    changes_data: dict[str, Any],
) -> str:
    provs = providers_data["providers"]
    provider_count = len(provs)
    product_count = sum(len(p["products"]) for p in provs)
    checked_at = short_date(providers_data["meta"].get("data_checked_at"))
    engine_ver = benchmarks["500k_20js"].get("engine_version", "0.3.0")

    b100 = {f"{e['provider']}/{e['product']}": e for e in benchmarks["100k_20js"]["estimates"]}
    b500 = {f"{e['provider']}/{e['product']}": e for e in benchmarks["500k_20js"]["estimates"]}
    b2m = {f"{e['provider']}/{e['product']}": e for e in benchmarks["2m_20js"]["estimates"]}
    b500js = {f"{e['provider']}/{e['product']}": e for e in benchmarks["500k_100js"]["estimates"]}

    # Sort by 500k_20js expected cost
    refs = sorted(
        b500.keys(),
        key=lambda r: (
            not b500[r]["feasible"],
            b500[r]["expected"]["monthly_cost_usd"] if b500[r]["feasible"] else 10**9,
        ),
    )

    def cell(entry: dict[str, Any]) -> str:
        if not entry.get("feasible") or not entry.get("expected"):
            return "N/A"
        c = fmt_usd(entry["expected"]["monthly_cost_usd"])
        plan = entry["expected"]["plan_name"]
        return f"**{c}** ({plan})"

    lines: list[str] = [
        "# Scraping API & AI Browser Pricing Tracker",
        "",
        "[![Weekly Pricing Sync](https://github.com/milesqi88/scraping-api-pricing-tracker/actions/workflows/sync.yml/badge.svg)](https://github.com/milesqi88/scraping-api-pricing-tracker/actions/workflows/sync.yml) "
        "[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) "
        "[![mcptry](https://mcptry.com/badge/com.scrapeselect/scrapeselect)](https://mcptry.com/servers/com.scrapeselect/scrapeselect) "
        f"![Tracked](https://img.shields.io/badge/tracked-{provider_count}%20providers%20%2F%20{product_count}%20products-2fe0c0)",
        "",
        f"An open, MIT-licensed benchmark tracking **{provider_count} web scraping APIs, web unlockers, and AI cloud browser providers ({product_count} products)** — converted from credits, per-request, per-GB, browser-hour, compute-unit, and output-token pricing into **one comparable monthly USD cost**, alongside a transparent **Self-Hosted Playwright / Crawlee TCO baseline**.",
        "",
        f"Data is automatically synced every week from **[ScrapeSelect]({SITE_URL})** (`ScrapeSelectBot` checks official pricing & billing documentation pages daily; changes are human-verified before publishing). Last verified: **{checked_at}** (cost engine `v{engine_ver}`).",
        "",
        f"> **Run your own workload (custom pages, JS %, anti-bot level, country, concurrency):** [{SITE_URL}/calculator]({SITE_URL}/calculator) · **Full verified price change log:** [{SITE_URL}/changes]({SITE_URL}/changes)",
        "",
        "![500,000 pages/month scraping cost chart](charts/500k-monthly-cost.svg)",
        "",
        "## 1. Monthly Cost at 100K, 500K & 2M Pages (20% JS Rendering)",
        "",
        "Standard mixed workload: **20% JavaScript rendering, medium anti-bot protection (30% protected pages), US targeting, 40 concurrent requests, monthly billing.** Every figure selects the cheapest published plan (including overages/top-ups) that fits the workload.",
        "",
        "| Product | Category | Billing | 100K pages/mo | 500K pages/mo | 2M pages/mo |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    for ref in refs:
        e = b500[ref]
        name = display_title(e["provider_name"], e["product_name"])
        url = f"{SITE_URL}/products/{ref}"
        cat = CATEGORY_LABELS.get(e["category"], e["category"])
        bill = BILLING_LABELS.get(e["billing_model"], e["billing_model"])
        lines.append(
            f"| [{name}]({url}) | {cat} | {bill} | {cell(b100[ref])} | {cell(b500[ref])} | {cell(b2m[ref])} |"
        )

    sh100 = benchmarks["100k_20js"].get("self_hosted_baseline")
    sh500 = benchmarks["500k_20js"].get("self_hosted_baseline")
    sh2m = benchmarks["2m_20js"].get("self_hosted_baseline")
    if sh100 and sh500 and sh2m:
        lines.append(
            f"| **Self-hosted Playwright / Crawlee (Infra only)** | DIY Baseline | VPS + Proxy + CAPTCHA | "
            f"**{fmt_usd(sh100['expected']['infra_monthly_usd'])}** | "
            f"**{fmt_usd(sh500['expected']['infra_monthly_usd'])}** | "
            f"**{fmt_usd(sh2m['expected']['infra_monthly_usd'])}** |"
        )
        lines.append(
            f"| **Self-hosted Playwright / Crawlee (All-in TCO)** | DIY Baseline | Infra + 8h/mo maint @ $75/hr | "
            f"**{fmt_usd(sh100['expected']['total_monthly_usd'])}** | "
            f"**{fmt_usd(sh500['expected']['total_monthly_usd'])}** | "
            f"**{fmt_usd(sh2m['expected']['total_monthly_usd'])}** |"
        )

    lines.extend(
        [
            "",
            f"*Note: Jina AI Reader bills strictly per output token (~2,000 tokens/page assumed) and does not document dedicated anti-bot/residential proxy unblocking — it excels on open docs/LLM grounding, while protected targets require an anti-bot API or unlocker. Compare any two providers head-to-head (e.g. [Jina AI vs Firecrawl]({SITE_URL}/compare/jina-vs-firecrawl), [Browserbase vs Steel]({SITE_URL}/compare/browserbase-vs-steel), [Decodo vs Oxylabs]({SITE_URL}/compare/decodo-vs-oxylabs), [Firecrawl vs ScrapingBee]({SITE_URL}/compare/firecrawl-vs-scrapingbee)) at [{SITE_URL}/compare]({SITE_URL}/compare).*",
            "",
            "## 2. 100% JavaScript Rendering (500K Pages/mo)",
            "",
            "Same 500K workload, but **every page requires a real headless browser (100% JS)** — comparing managed APIs against AI cloud browser providers (Browserbase, Steel, Hyperbrowser, Browserless, Bright Data Scraping Browser):",
            "",
            "| Product | Category | Expected / mo | Low – High Range | Cost / 1K pages | Plan |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )

    refs_js = sorted(
        b500js.keys(),
        key=lambda r: (
            not b500js[r]["feasible"],
            b500js[r]["expected"]["monthly_cost_usd"] if b500js[r]["feasible"] else 10**9,
        ),
    )
    for ref in refs_js:
        e = b500js[ref]
        name = display_title(e["provider_name"], e["product_name"])
        url = f"{SITE_URL}/products/{ref}"
        cat = CATEGORY_LABELS.get(e["category"], e["category"])
        if e["feasible"] and e["expected"]:
            lo = fmt_usd(e["low"]["monthly_cost_usd"]) if e.get("low") else "—"
            hi = fmt_usd(e["high"]["monthly_cost_usd"]) if e.get("high") else "—"
            exp = fmt_usd(e["expected"]["monthly_cost_usd"])
            per1k = fmt_usd(e["expected"]["cost_per_1k_pages_usd"])
            plan = e["expected"]["plan_name"]
            lines.append(
                f"| [{name}]({url}) | {cat} | **{exp}** | {lo} – {hi} | {per1k} | {plan} |"
            )

    sh_js = benchmarks["500k_100js"].get("self_hosted_baseline")
    if sh_js:
        lines.append(
            f"| **Self-hosted Playwright (Infra only)** | DIY Baseline | **{fmt_usd(sh_js['expected']['infra_monthly_usd'])}** | "
            f"{fmt_usd(sh_js['low']['infra_monthly_usd'])} – {fmt_usd(sh_js['high']['infra_monthly_usd'])} | "
            f"{fmt_usd(sh_js['expected']['infra_cost_per_1k_pages_usd'])} | "
            f"{sh_js['expected']['worker_nodes']} nodes + {sh_js['expected']['proxy_gb']:.0f} GB |"
        )
        lines.append(
            f"| **Self-hosted Playwright (All-in TCO)** | DIY Baseline | **{fmt_usd(sh_js['expected']['total_monthly_usd'])}** | "
            f"{fmt_usd(sh_js['low']['total_monthly_usd'])} – {fmt_usd(sh_js['high']['total_monthly_usd'])} | "
            f"{fmt_usd(sh_js['expected']['total_cost_per_1k_pages_usd'])} | "
            f"incl. {sh_js['expected']['maintenance_hours']}h/mo maint |"
        )

    lines.extend(
        [
            "",
            "## 3. Verified Price & Billing Terms Changelog",
            "",
            f"Real pricing, credit-rollover, and plan-structure changes detected from official vendor pages and confirmed by human review ([full log + RSS + email alerts]({SITE_URL}/changes)):",
            "",
            "| Date | Provider | Type | Verified Change |",
            "| --- | --- | --- | --- |",
        ]
    )

    for c in changes_data.get("changes", [])[:15]:
        dt = short_date(c.get("detected_at"))
        prov = c.get("provider_name", "")
        if c.get("product_name"):
            prov = f"{prov} · {c['product_name']}"
        kind = CHANGE_LABELS.get(c.get("change_type", ""), c.get("change_type", ""))
        summary = (c.get("summary") or "").replace("|", "\\|")
        cid = c.get("id", "")
        link = f"[{summary}]({SITE_URL}/changes/{cid})" if cid else summary
        lines.append(f"| {dt} | {prov} | `{kind}` | {link} |")

    lines.extend(
        [
            "",
            "## 4. Machine-Readable Datasets (MIT)",
            "",
            "Every weekly sync updates four ready-to-use files in [`data/`](data/):",
            "",
            "- [`data/benchmarks.json`](data/benchmarks.json) — Full low/expected/high monthly estimates + self-hosted Playwright TCO baseline for 100K, 500K, 2M (20% JS) and 500K (100% JS).",
            "- [`data/benchmarks-500k.csv`](data/benchmarks-500k.csv) — Flat CSV for quick spreadsheet/Python analysis.",
            "- [`data/providers.json`](data/providers.json) — All 15 providers, 17 products, starting prices, free-tier flags, and freshness metadata.",
            "- [`data/changes.json`](data/changes.json) — Structured verified pricing & billing-terms changelog with source URLs.",
            "",
            "## 5. Query Live via MCP (Claude Code / Cursor / Windsurf)",
            "",
            f"ScrapeSelect is listed in the official MCP Registry as `com.scrapeselect/scrapeselect` (`{SITE_URL}/mcp`, read-only, no API key required):",
            "",
            "```bash",
            "# Claude Code one-liner",
            f"claude mcp add --transport http scrapeselect {SITE_URL}/mcp",
            "```",
            "",
            "```json",
            "{",
            '  "mcpServers": {',
            '    "scrapeselect": {',
            f'      "url": "{SITE_URL}/mcp"',
            "    }",
            "  }",
            "}",
            "```",
            "",
            "Or call the REST API directly (no signup):",
            "",
            "```bash",
            f"curl -s {SITE_URL}/api/v1/providers | jq '.providers | length'",
            "```",
            "",
            "## Methodology & Independence",
            "",
            f"- Every rate in this dataset cites a verbatim official vendor URL and verification date ([methodology]({SITE_URL}/methodology)).",
            "- Estimates use published list prices (excluding temporary promos and taxes) and never fabricate missing tiers.",
            f"- Editorial independence: affiliate links on ScrapeSelect never affect cost estimates or recommendation rankings ([disclosure]({SITE_URL}/disclosure)).",
            f"- Spot a vendor pricing change or mismatch? Open an issue here or email `hello@scrapeselect.com`.",
            "",
        ]
    )
    return "\n".join(lines)


def write_csv(est_500k: dict[str, Any], path: Path) -> None:
    fieldnames = [
        "provider",
        "product",
        "display_name",
        "category",
        "billing_model",
        "feasible",
        "plan_name",
        "low_usd",
        "expected_usd",
        "high_usd",
        "cost_per_1k_pages_usd",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for e in est_500k["estimates"]:
            writer.writerow(
                {
                    "provider": e["provider"],
                    "product": e["product"],
                    "display_name": display_title(e["provider_name"], e["product_name"]),
                    "category": e["category"],
                    "billing_model": e["billing_model"],
                    "feasible": e["feasible"],
                    "plan_name": e["expected"]["plan_name"] if e.get("expected") else "",
                    "low_usd": e["low"]["monthly_cost_usd"] if e.get("low") else "",
                    "expected_usd": e["expected"]["monthly_cost_usd"] if e.get("expected") else "",
                    "high_usd": e["high"]["monthly_cost_usd"] if e.get("high") else "",
                    "cost_per_1k_pages_usd": (
                        e["expected"]["cost_per_1k_pages_usd"] if e.get("expected") else ""
                    ),
                }
            )
        sh = est_500k.get("self_hosted_baseline")
        if sh:
            writer.writerow(
                {
                    "provider": "self-hosted",
                    "product": "playwright-infra-only",
                    "display_name": "Self-hosted Playwright / Crawlee (Infra only)",
                    "category": "diy_baseline",
                    "billing_model": "infra_only",
                    "feasible": True,
                    "plan_name": f"{sh['expected']['worker_nodes']} nodes + {sh['expected']['proxy_gb']} GB proxy",
                    "low_usd": sh["low"]["infra_monthly_usd"],
                    "expected_usd": sh["expected"]["infra_monthly_usd"],
                    "high_usd": sh["high"]["infra_monthly_usd"],
                    "cost_per_1k_pages_usd": sh["expected"]["infra_cost_per_1k_pages_usd"],
                }
            )
            writer.writerow(
                {
                    "provider": "self-hosted",
                    "product": "playwright-all-in-tco",
                    "display_name": "Self-hosted Playwright / Crawlee (All-in TCO)",
                    "category": "diy_baseline",
                    "billing_model": "all_in_tco",
                    "feasible": True,
                    "plan_name": f"Infra + {sh['expected']['maintenance_hours']}h/mo maint",
                    "low_usd": sh["low"]["total_monthly_usd"],
                    "expected_usd": sh["expected"]["total_monthly_usd"],
                    "high_usd": sh["high"]["total_monthly_usd"],
                    "cost_per_1k_pages_usd": sh["expected"]["total_cost_per_1k_pages_usd"],
                }
            )


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    providers = fetch_json("/providers")
    changes = fetch_json("/changes")
    benchmarks: dict[str, dict[str, Any]] = {}
    for key, _desc, workload in WORKLOADS:
        benchmarks[key] = fetch_json("/estimate", {"workload": workload})

    synced_at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    checked_date = short_date(providers["meta"].get("data_checked_at"))

    (DATA_DIR / "providers.json").write_text(
        json.dumps(providers, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (DATA_DIR / "changes.json").write_text(
        json.dumps(changes, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (DATA_DIR / "benchmarks.json").write_text(
        json.dumps(
            {
                "synced_at": synced_at,
                "source": SITE_URL,
                "workloads": {k: {"label": label, "result": benchmarks[k]} for k, label, _ in WORKLOADS},
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    write_csv(benchmarks["500k_20js"], DATA_DIR / "benchmarks-500k.csv")

    svg = generate_500k_svg(benchmarks["500k_20js"], checked_date)
    (CHARTS_DIR / "500k-monthly-cost.svg").write_text(svg, encoding="utf-8")

    readme = render_readme(providers, benchmarks, changes)
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(
        f"Synced {len(providers['providers'])} providers, "
        f"{len(changes.get('changes', []))} changes, 4 benchmarks, SVG chart & README.md"
    )


if __name__ == "__main__":
    main()
