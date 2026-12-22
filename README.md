# SEC Form D Startup Funding & Executive Leads API (EDGAR)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/RHzTYgUIXi0/maxresdefault.jpg)](https://youtu.be/RHzTYgUIXi0)
> **Watch the live walkthrough:** [SEC Form D Startup Funding & CEO Leads API ($8/1k vs $80/1k | n8n + MCP Demo)](https://youtu.be/RHzTYgUIXi0)

Fast, zero-proxy **SEC EDGAR Form D private startup funding scraper** — extract newly funded startups, exact USD raised, founder & executive names, phone numbers, industry group, Rule 506(b)/506(c) exemption, and investor counts at **`$8 / 1,000` filings** (`$0.008/filing`, `$0/mo` minimum — 10x cheaper than `$80/1k` scrapers).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free SEC Form D Startup Funding Lookup](https://vimplement-tools.pages.dev/sec-form-d-lookup/)
> - **Technical Guide & Comparison:** [SEC Form D Startup Funding Leads & n8n Guide](https://vimplement-tools.pages.dev/guides/sec-form-d-startup-funding-leads-n8n/) · [SEC EDGAR API Alternative (Form D, 4, 8-K & 13F vs Incumbents)](https://vimplement-tools.pages.dev/sec-edgar-api-alternative/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Async Done-For-You 48h Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=sec)

## Why Use This API vs `$80/1k` Scrapers, Crunchbase & PitchBook

| Feature | This Actor (`vimplement`) | `$80/1k` Form D Scrapers | Crunchbase / PitchBook |
| --- | --- | --- | --- |
| **Pricing** | **`$8 / 1,000` filings** (`$0.008/filing`, `$0/mo`) | `$80 / 1,000` (10x higher) | Paid annual / enterprise seat contracts |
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
- **Optional Done-For-You 48h Async SEC Funding Pipeline (`$299` flat):** [Request an async daily Form D alerts pipeline wired into Slack, HubSpot, Clay, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=sec) — `$0` retainer, no calls required.

## What This Actor Extracts

- **Official SEC EDGAR EFTS + `primary_doc.xml`:** Direct structured XML parsing with zero browsers, zero proxies, and zero SEC API keys required.
- **Startup-Only Mode (`excludePooledFunds: true`):** Automatically skips hedge funds and pooled investment funds so B2B sales, recruiting, and VC teams see operating startups and private companies raising fresh capital.
- **Executive & Direct Phone Leads:** Extracts every `relatedPersonInfo` (Executive Officers, Directors, Promoters), signatory name & title (`CEO`, `Manager`, `CFO`), corporate phone number, and headquarters address.
- **Exact Capital Raised:** `amountSoldUsd`, `totalOfferingUsd`, `amountRemainingUsd`, `minInvestmentUsd`, `investorCount`, `dateOfFirstSale`, `securityTypes`, and `Rule 506(b)` / `Rule 506(c)` exemption codes.
- **Delta Monitoring (`onlyNew: true`):** Tracks seen SEC accession numbers in a named Apify Key-Value Store (`sec-form-d-seen`) so scheduled daily runs never double-charge for previously fetched filings.

## Transparent Pay-Per-Event Pricing

- **Actor start:** `$0.001`
- **Per extracted Form D filing (`filing-extracted`):** `$0.008` (`$8` per `1,000` filings — filtered-out pooled funds and already-seen `onlyNew` filings are free).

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

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Technical Guide:** [SEC Form D Startup Funding Leads & n8n Guide](https://vimplement-tools.pages.dev/guides/sec-form-d-startup-funding-leads-n8n/) — filter operating startups vs pooled funds and route newly funded CEOs into Slack, HubSpot, or Clay.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [SEC Form D Startup Funding Lookup](https://vimplement-tools.pages.dev/sec-form-d-lookup/).
- **Optional Done-For-You 48h Async Pipeline Setup (`$299` flat):** [Request an async Form D / VC / Slack / HubSpot / Clay / n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=sec) — delivered async in 48 hours, fixed price, no calls or retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[SEC Form 4 Insider Buying & Selling API](https://apify.com/vimplement/sec-form-4-insider-trading-api)** (`$6/1k`) — Real-time CEO/CFO insider buys & 10b5-1 flags
- **[SEC Form 13F Hedge Fund & Institutional Holdings API](https://apify.com/vimplement/sec-form-13f-hedge-fund-holdings-api)** (`$6/1k`) — Quarterly institutional equity & options holdings
- **[SAM.gov US Federal Contracts & Contracting Officers API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[Kalshi & Polymarket Prediction Markets API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$4/1k`) — Live YES/NO odds, spreads & volume
- **[Website Contact, Pixel & Tech Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher)** (`$5/1k`) — Emails, phones, 21+ pixels & tech stack
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$3/1k`) — Live deliverability & provider check
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — SEC EDGAR, GovCon, FDA, jobs, docs, lead gen & AI search
