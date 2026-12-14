# SEC Form D Startup Funding & Executive Leads API (EDGAR)

Fast, zero-proxy **SEC EDGAR Form D private startup funding scraper** — extract newly funded startups, exact USD raised, founder & executive names, phone numbers, industry group, Rule 506(b)/506(c) exemption, and investor counts at **`$8 / 1,000` filings** (10x cheaper than `$80/1k` scrapers).

Try a free live browser lookup (no signup) at **[vimplement-tools.pages.dev/sec-form-d-lookup/](https://vimplement-tools.pages.dev/sec-form-d-lookup/)**, then automate daily VC/B2B funding alerts here.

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

## Use with MCP (Claude Desktop, Cursor, Windsurf) & n8n

```text
https://mcp.apify.com/?actors=vimplement/sec-form-d-startup-funding-leads-api
```

Grab **[15 Free n8n Workflows](https://github.com/bergvictor/vimplement-mcp-toolkit)** & Claude/Cursor MCP configs for all **[16+ Zero-Proxy Apify APIs](https://apify.com/vimplement)**, or try all **[14 Free Live Browser Tools](https://vimplement-tools.pages.dev)**.

---

### More Fast Zero-Proxy Actors by Victor (`vimplement`)
- **[SAM.gov US Federal Contracts & Contracting Officers API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[Kalshi & Polymarket Prediction Markets API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$4/1k`) — Live YES/NO odds, spreads & volume
- **[Website Contact, Pixel & Tech Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher)** (`$5/1k`) — Emails, phones, 21+ pixels & tech stack
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$3/1k`) — Live deliverability & provider check
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation
