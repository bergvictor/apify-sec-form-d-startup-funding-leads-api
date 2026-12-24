# SEC Form D Startup Funding & Executive Leads API (EDGAR)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/RHzTYgUIXi0/maxresdefault.jpg)](https://youtu.be/RHzTYgUIXi0)
> **Watch the live walkthrough:** [SEC Form D Startup Funding & CEO Leads API ($4/1k vs $80/1k | n8n + MCP Demo)](https://youtu.be/RHzTYgUIXi0)

Fast, zero-proxy **SEC EDGAR Form D private startup funding scraper** — extract newly funded startups, exact USD raised, founder & executive names, phone numbers, industry group, Rule 506(b)/506(c) exemption, and investor counts at **`$4 / 1,000` filings** (`$0.004/filing` on Free; down to **`$2.40 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum — 20x cheaper than `$80/1k` scrapers).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free SEC Form D Startup Funding Lookup](https://vimplement-tools.pages.dev/sec-form-d-lookup/)
> - **Glama-Verified Zero-Auth Remote MCP & `x402` USDC:** [15-Tool Remote MCP (`0` API keys, `v1.24.0`)](https://vimplement-tools.pages.dev/mcp-server/) · [Live `/api/mcp` Endpoint](https://vimplement-tools.pages.dev/api/mcp) · [`x402` Base Mainnet USDC (`$0.005–$0.01/call`)](https://vimplement-tools.pages.dev/x402/) · [OpenAPI 3.0.3](https://vimplement-tools.pages.dev/api/x402/openapi.json)
> - **Technical Guide, Comparison & MIT MCP:** [SEC Form D Startup Funding Leads & n8n Guide](https://vimplement-tools.pages.dev/guides/sec-form-d-startup-funding-leads-n8n/) · [SEC EDGAR API Alternative (Form D, 4, 8-K & 13F)](https://vimplement-tools.pages.dev/sec-edgar-api-alternative/) · [Standalone MIT SEC EDGAR MCP Server](https://github.com/bergvictor/sec-edgar-mcp-server)
> - **Ecosystem & Done-For-You Builds:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Automation Packages (`$499–$1,499`)](https://vimplement-tools.pages.dev/automation-packages/) · [Async `$299` SEC Setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=sec)

## Why Use This API vs `$80/1k` Scrapers, Crunchbase & PitchBook

| Feature | This Actor (`vimplement`) | `$80/1k` Form D Scrapers | Crunchbase / PitchBook |
| --- | --- | --- | --- |
| **Pricing** | **`$4 / 1,000` filings** (`$0.004/filing`; Gold **`$2.40/1k`**, `$0.00005` start, `$0/mo`) | `$80 / 1,000` (20x higher) | Paid annual / enterprise seat contracts |
| **Data Source & Freshness** | **Direct SEC EDGAR EFTS + `primary_doc.xml` (zero lag)** | SEC EDGAR | Self-reported / PR-delayed rounds |
| **Proxies / API Keys** | **None required** | Varies by vendor | Paid seat & API tier gating |
| **Startup-Only & Exec Leads** | **`excludePooledFunds`, `minAmountSoldUsd`, CEOs & phones** | Often bills hedge funds too | Limited raw Form D XML export |
| **Delta Deduplication (`onlyNew`)** | **Built-in KV store (`sec-form-d-seen`, dupes free)** | DIY database | Manual saved-list exports |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | Custom HTTP | No native MCP |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "sec-form-d": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/sec-form-d-startup-funding-leads-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~sec-form-d-startup-funding-leads-api/run-sync-get-dataset-items`
- **Glama-Verified Healthy Zero-Auth Remote MCP (`0` API keys):** Prefer instant access without an Apify token? Connect directly to [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`claude mcp add --transport http vimplement-live https://vimplement-tools.pages.dev/api/mcp` — exposes **`sec_formd_startups`** + 14 other live tools, `v1.24.0`).
- **Standalone MIT Local MCP Server:** [github.com/bergvictor/sec-edgar-mcp-server](https://github.com/bergvictor/sec-edgar-mcp-server) — zero-key open-source `stdio` MCP server in the Official Global MCP Registry (`io.github.bergvictor/sec-edgar-mcp-server`) covering SEC Form D startup funding, Form 4 insider trades, 13F holdings & Form 8-K.

## Zero-Friction Access: Remote MCP, `x402` Base USDC & Done-For-You Automation

Pick the integration layer that fits your workflow — from zero-auth agent previews to automated VC & B2B deal-flow pipelines:

- **Glama-Verified Healthy Zero-Auth Remote MCP (`15` live tools, `v1.24.0`, `0` API keys):** Connect Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf straight to **[`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp)** (Streamable HTTP) to call **`sec_formd_startups`** alongside 14 live SEC EDGAR, GovCon, prediction-market, regulatory, and e-commerce tools with zero signup. Generate ready-to-paste client configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**.
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01/call`, zero signup):** Autonomous AI agents and outbound enrichment bots can call **[`/api/x402/sec-form-d`](https://vimplement-tools.pages.dev/x402/)** directly for **`$0.01` USDC/call** (up to `15` live parsed Form D private funding filings with executives & phones per call — zero accounts or API keys). Browse all 15 x402 routes at **[vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/)** or load the machine-readable **[OpenAPI 3.0.3 spec](https://vimplement-tools.pages.dev/api/x402/openapi.json)**.
- **Done-For-You 48-Hour n8n / MCP Automation Packages (`$499–$1,499`):** Want a production daily newly funded startup pipeline wired into n8n, Slack, HubSpot, Clay, or Sheets with `excludePooledFunds`, `onlyNew` deduplication, and error alerting shipped async in 48 hours? View fixed-price packages at **[vimplement-tools.pages.dev/automation-packages/](https://vimplement-tools.pages.dev/automation-packages/)** (`$0` retainer, full workflow ownership), or request a lightweight **[`$299` async single-Actor SEC preset](https://vimplement-tools.pages.dev/dfy-setup/?preset=sec)**.

## What This Actor Extracts

- **Official SEC EDGAR EFTS + `primary_doc.xml`:** Direct structured XML parsing with zero browsers, zero proxies, and zero SEC API keys required.
- **Startup-Only Mode (`excludePooledFunds: true`):** Automatically skips hedge funds and pooled investment funds so B2B sales, recruiting, and VC teams see operating startups and private companies raising fresh capital.
- **Executive & Direct Phone Leads:** Extracts every `relatedPersonInfo` (Executive Officers, Directors, Promoters), signatory name & title (`CEO`, `Manager`, `CFO`), corporate phone number, and headquarters address.
- **Exact Capital Raised:** `amountSoldUsd`, `totalOfferingUsd`, `amountRemainingUsd`, `minInvestmentUsd`, `investorCount`, `dateOfFirstSale`, `securityTypes`, and `Rule 506(b)` / `Rule 506(c)` exemption codes.
- **Delta Monitoring (`onlyNew: true`):** Tracks seen SEC accession numbers in a named Apify Key-Value Store (`sec-form-d-seen`) so scheduled daily runs never double-charge for previously fetched filings.

## Transparent Pay-Per-Event Pricing

- **Actor start (`apify-actor-start`):** `$0.00005` per run (per GB memory, min 1 event)
- **Per extracted Form D filing (`filing-extracted`):** filtered-out pooled funds and already-seen `onlyNew` filings are free, with automatic Apify tier discounts up to **40% off**

| Apify Plan Tier | Per Form D Filing (`filing-extracted`) | Per 1,000 Filings | Volume Discount |
| --- | --- | --- | --- |
| **FREE** | `$0.004` | **`$4.00`** | Standard |
| **BRONZE** | `$0.0034` | **`$3.40`** | 15% off |
| **SILVER** | `$0.0028` | **`$2.80`** | 30% off |
| **GOLD / PLATINUM / DIAMOND** | `$0.0024` | **`$2.40`** | **40% off** |

> **Cost example:** Pulling `1,000` freshly funded startup Form D filings with CEO names & direct phones costs **`$4.00`** on Free (or **`$2.40`** on Gold) + `$0.00005` start — 20x–33x cheaper than `$80/1k` Form D scrapers.

## Example Input

```json
{
  "query": "AI",
  "daysBack": 14,
  "states": ["CA", "NY"],
  "excludePooledFunds": true,
  "minAmountSoldUsd": 500000,
  "onlyNew": false,
  "maxResults": 15
}
```

## Example Output Item

```json
{
  "accessionNumber": "0002169969-26-000001",
  "cik": "0002169969",
  "formType": "D",
  "fileDate": "2026-12-11",
  "companyName": "Acme Quantum AI Inc.",
  "entityType": "Corporation",
  "industryGroup": "Other Technology",
  "exemption": "Rule 506(b)",
  "totalOfferingUsd": 5000000,
  "amountSoldUsd": 3250000,
  "investorCount": 14,
  "signerName": "Jane Founder",
  "signerTitle": "Chief Executive Officer",
  "executives": ["Jane Founder"],
  "phone": "415-555-0199",
  "city": "SAN FRANCISCO",
  "state": "CA",
  "secUrl": "https://www.sec.gov/Archives/edgar/data/2169969/000216996926000001/primary_doc.xml"
}
```

## Official Global MCP Registry, Remote MCP, `x402` & Automation Hubs

Connect this Actor alongside our **Glama-Verified Healthy Zero-Auth Remote MCP (`15` live tools)**, **`x402` Base Mainnet USDC endpoints**, and all **22 Live APIs** in seconds:

- **Glama-Verified Healthy Zero-Auth Remote MCP (`15` live tools, `0` API keys):** [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`sec_formd_startups` + 14 live tools) & [Interactive MCP Config Generator](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01/call`):** [vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/) (`$0.01/call` at `/api/x402/sec-form-d`, zero API keys) & [OpenAPI 3.0.3 Spec (`/api/x402/openapi.json`)](https://vimplement-tools.pages.dev/api/x402/openapi.json).
- **Official Global MCP Registry (`v1.24.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Standalone MIT SEC EDGAR MCP Server:** [github.com/bergvictor/sec-edgar-mcp-server](https://github.com/bergvictor/sec-edgar-mcp-server) — open-source zero-key `stdio` MCP server in the Official Global MCP Registry (`io.github.bergvictor/sec-edgar-mcp-server`).
- **Technical Guide & Comparison:** [SEC Form D Startup Funding Leads & n8n Guide](https://vimplement-tools.pages.dev/guides/sec-form-d-startup-funding-leads-n8n/) · [SEC EDGAR API Alternative](https://vimplement-tools.pages.dev/sec-edgar-api-alternative/) — filter operating startups vs pooled funds and route newly funded CEOs into Slack, HubSpot, or Clay.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [SEC Form D Startup Funding Lookup](https://vimplement-tools.pages.dev/sec-form-d-lookup/).
- **Done-For-You 48h Async Automation Packages (`$499–$1,499`):** [Fixed-price n8n, MCP, Slack & CRM builds](https://vimplement-tools.pages.dev/automation-packages/) — delivered async in 48 hours to 4 days with `onlyNew` dedup and full ownership (`$0` retainer), plus optional [`$299` async single-Actor SEC setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=sec).

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[SEC Form 4 Insider Buying & Selling API](https://apify.com/vimplement/sec-form-4-insider-trading-api)** (`$3.50/1k`) — Real-time CEO/CFO insider buys & 10b5-1 flags
- **[SEC Form 13F Hedge Fund & Institutional Holdings API](https://apify.com/vimplement/sec-form-13f-hedge-fund-holdings-api)** (`$3/1k`) — Quarterly institutional equity & options holdings
- **[SAM.gov US Federal Contracts & Contracting Officers API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$3/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[Kalshi & Polymarket Prediction Markets API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$2.50/1k`) — Live YES/NO odds, spreads & volume
- **[Website Contact, Pixel & Tech Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher)** (`$2/1k`) — Emails, phones, 21+ pixels & tech stack
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$1.50/1k`) — Live deliverability & provider check
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — SEC EDGAR, GovCon, FDA, jobs, docs, lead gen & AI search
