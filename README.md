# ClinicalTrials.gov Studies, Sponsors & PI Contacts API

Fast, zero-proxy **ClinicalTrials.gov API v2 scraper** for biotech/pharma business development, CROs, patient-recruitment agencies, life-science recruiters, and AI research agents at **`$4 / 1,000` studies**.

Try a free live browser search (no signup) at **[vimplement-tools.pages.dev/clinical-trials-finder/](https://vimplement-tools.pages.dev/clinical-trials-finder/)**, then run bulk cursor-paginated exports & daily delta alerts here.

## What This Actor Extracts

- **Official ClinicalTrials.gov v2 JSON API:** Direct cursor-paginated (`pageToken`) extraction — up to 100 full studies per request in ~1.5 seconds with zero browsers, zero proxies, and zero API keys.
- **Direct Researcher & Coordinator Contacts:** Central contacts + site-level contacts with names, lowercase direct `.edu`/`.org`/pharma emails, phone numbers, and Principal Investigator + hospital affiliation.
- **Commercial Pharma / Biotech Mode (`industrySponsorsOnly: true`):** Filter `leadSponsor.class == INDUSTRY` to focus exclusively on commercial biotech, pharma, and medical device sponsors.
- **Granular Clinical Filters:** Filter by `condition`, `intervention` (drug/biologic/device), `sponsor`, `location`, `statuses` (`RECRUITING`, `NOT_YET_RECRUITING`, etc.), `phases` (`PHASE1`–`PHASE4`), and `requireContactEmail`.
- **Delta Monitoring (`onlyNew: true`):** Persists seen `NCT` IDs in a named Apify Key-Value Store (`clinicaltrials-seen`) so daily scheduled biotech monitors only emit and charge for newly listed trials.

## Transparent Pay-Per-Event Pricing

- **Actor start:** `$0.001`
- **Per extracted study (`study-extracted`):** `$0.004` (`$4` per `1,000` studies — filtered-out and already-seen `onlyNew` studies are free).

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

## Use with MCP (Claude Desktop, Cursor, Windsurf) & n8n

```text
https://mcp.apify.com/?actors=vimplement/clinicaltrials-gov-studies-contacts-api
```

Grab **[15 Free n8n Workflows](https://github.com/bergvictor/vimplement-mcp-toolkit)** & Claude/Cursor MCP configs for all **[16+ Zero-Proxy Apify APIs](https://apify.com/vimplement)**, or try all **[14 Free Live Browser Tools](https://vimplement-tools.pages.dev)**.

---

### More Fast Zero-Proxy Actors by Victor (`vimplement`)
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$8/1k`) — Private USD funding rounds, CEOs & phones
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[Kalshi & Polymarket Odds API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$4/1k`) — Live YES/NO %, spreads & 24h volume
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$3/1k`) — Live deliverability & provider check
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation
