# ClinicalTrials.gov Studies, Sponsors & PI Contacts API

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/ER1nfBC8x9Q/maxresdefault.jpg)](https://youtu.be/ER1nfBC8x9Q)
> **Watch the live walkthrough:** [ClinicalTrials.gov Studies & PI Contacts API ($2.50/1k | Biotech n8n + MCP Demo)](https://youtu.be/ER1nfBC8x9Q)

Fast, zero-proxy **ClinicalTrials.gov API v2 scraper** for biotech/pharma BD, CROs, patient-recruitment agencies, life-science recruiters, and AI research agents — extract recruiting trials, sponsors, phases, hospital sites, and direct researcher/coordinator emails at **`$2.50 / 1,000` studies** (`$0.0025/study` on Free; down to **`$1.50 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free ClinicalTrials.gov Studies & Contacts Finder](https://vimplement-tools.pages.dev/clinical-trials-finder/)
> - **BOFU Comparison, Guide & MIT MCP:** [Pharma, Biotech & FDA API Suite (ClinicalTrials + 510(k) + Drug Shortages)](https://vimplement-tools.pages.dev/pharma-biotech-fda-api/) · [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/) · [Standalone MIT Biotech & FDA MCP Server](https://github.com/bergvictor/biotech-fda-mcp-server)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Async Done-For-You 48h Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=biotech)

## Why Use This API vs `$500–$2,000+/mo` Citeline, Trialtrove & Cortellis

| Feature | This Actor (`vimplement`) | Citeline / Trialtrove / Cortellis | DIY ClinicalTrials.gov Scripts |
| --- | --- | --- | --- |
| **Pricing** | **`$2.50 / 1,000` studies** (`$0.0025/study`; Gold **`$1.50/1k`**, `$0.00005` start, `$0/mo`) | `$500–$2,000+/mo` annual license | Engineering & hosting time |
| **Proxies / API Keys** | **None required** (official v2 JSON API) | Enterprise login / gated API add-on | Cursor `pageToken` & retry logic |
| **PI & Site Contacts** | **Central + site names, emails, phones & PIs** | Manual portal / export caps | Deep nested JSON flattening |
| **Pre-Billing Filters** | **Condition, phase, `industrySponsorsOnly`, `requireContactEmail` (free to skip)** | Portal UI saved searches | Pull & discard non-matching studies |
| **Delta Deduplication (`onlyNew`)** | **Built-in KV store (`clinicaltrials-seen`, dupes free)** | Email digests only | DIY state database |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No native MCP | Custom HTTP glue |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "clinicaltrials-gov": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/clinicaltrials-gov-studies-contacts-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~clinicaltrials-gov-studies-contacts-api/run-sync-get-dataset-items`
- **Standalone MIT Local MCP Server:** [github.com/bergvictor/biotech-fda-mcp-server](https://github.com/bergvictor/biotech-fda-mcp-server) — zero-key open-source `stdio` MCP server (`io.github.bergvictor/biotech-fda-mcp-server`) covering ClinicalTrials.gov v2, OpenFDA 510(k), recalls & drug shortages.
- **Optional Done-For-You 48h Async Biotech Pipeline (`$299` flat):** [Request an async daily trial & PI contact alert pipeline wired into Slack, HubSpot, Clay, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=biotech) — `$0` retainer, no calls required.

## What This Actor Extracts

- **Official ClinicalTrials.gov v2 JSON API:** Direct cursor-paginated (`pageToken`) extraction — up to 100 full studies per request in ~1.5 seconds with zero browsers, zero proxies, and zero API keys.
- **Direct Researcher & Coordinator Contacts:** Central contacts + site-level contacts with names, lowercase direct `.edu`/`.org`/pharma emails, phone numbers, and Principal Investigator + hospital affiliation.
- **Commercial Pharma / Biotech Mode (`industrySponsorsOnly: true`):** Filter `leadSponsor.class == INDUSTRY` to focus exclusively on commercial biotech, pharma, and medical device sponsors.
- **Granular Clinical Filters:** Filter by `condition`, `intervention` (drug/biologic/device), `sponsor`, `location`, `statuses` (`RECRUITING`, `NOT_YET_RECRUITING`, etc.), `phases` (`PHASE1`–`PHASE4`), and `requireContactEmail`.
- **Delta Monitoring (`onlyNew: true`):** Persists seen `NCT` IDs in a named Apify Key-Value Store (`clinicaltrials-seen`) so daily scheduled biotech monitors only emit and charge for newly listed trials.

## Transparent Pay-Per-Event Pricing

- **Actor start (`apify-actor-start`):** `$0.00005` per run (per GB memory, min 1 event)
- **Per extracted study (`study-extracted`):** filtered-out and already-seen `onlyNew` studies are free, with automatic Apify tier discounts up to **40% off**

| Apify Plan Tier | Per Study (`study-extracted`) | Per 1,000 Studies | Volume Discount |
| --- | --- | --- | --- |
| **FREE** | `$0.0025` | **`$2.50`** | Standard |
| **BRONZE** | `$0.0021` | **`$2.10`** | 16% off |
| **SILVER** | `$0.00175` | **`$1.75`** | 30% off |
| **GOLD / PLATINUM / DIAMOND** | `$0.0015` | **`$1.50`** | **40% off** |

> **Cost example:** Extracting `1,000` ClinicalTrials.gov v2 studies with biotech sponsors & PI emails costs **`$2.50`** on Free (or **`$1.50`** on Gold) + `$0.00005` start — vs `$500–$2,000+/mo` on Citeline, Trialtrove, or Cortellis.

## Example Input

```json
{
  "condition": "oncology",
  "statuses": ["RECRUITING"],
  "industrySponsorsOnly": true,
  "requireContactEmail": true,
  "maxResults": 25
}
```

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Standalone MIT Biotech & FDA MCP Server:** [github.com/bergvictor/biotech-fda-mcp-server](https://github.com/bergvictor/biotech-fda-mcp-server) — open-source zero-key `stdio` MCP server in the Official Global MCP Registry (`io.github.bergvictor/biotech-fda-mcp-server`).
- **Technical Guide:** [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/) — connect ClinicalTrials.gov, OpenFDA, and 20 other zero-proxy APIs straight into Claude Code and Cursor.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [ClinicalTrials.gov Studies & Contacts Finder](https://vimplement-tools.pages.dev/clinical-trials-finder/).
- **Optional Done-For-You 48h Async Pipeline Setup (`$299` flat):** [Request an async biotech / ClinicalTrials Slack, HubSpot, Clay, or n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=biotech) — delivered async in 48 hours, fixed price, no calls or retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[FDA 510(k) Medical Devices & Recalls API](https://apify.com/vimplement/openfda-medical-devices-recalls-api)** (`$2.50/1k`) — 510(k) clearances & Class I/II/III recalls
- **[OpenFDA Drug Shortages & NDC Approvals API](https://apify.com/vimplement/openfda-drug-shortages-ndc-approvals-api)** (`$2.50/1k`) — Live FDA drug shortages & Drugs@FDA approvals
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$4/1k`) — Private USD funding rounds, CEOs & phones
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$3/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$1.50/1k`) — Live deliverability & provider check
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — Healthcare/FDA, SEC EDGAR, GovCon, jobs, docs, lead gen & AI search
