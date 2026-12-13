"""Apify Actor entry point for ClinicalTrials.gov Studies, Sponsors & PI Contacts API."""
from __future__ import annotations

from typing import Any

import httpx
from apify import Actor

from .parser import matches_filters, normalize_study

CT_URL = "https://clinicaltrials.gov/api/v2/studies"
HEADERS = {
    "User-Agent": "VimplementClinicalTrialsAPI/1.0 (+https://apify.com/vimplement)",
    "Accept": "application/json",
}
SEEN_KEY = "SEEN_NCT_IDS"


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        condition = str(inp.get("condition") or "").strip()
        intervention = str(inp.get("intervention") or "").strip()
        sponsor = str(inp.get("sponsor") or "").strip()
        location = str(inp.get("location") or "").strip()
        statuses = [str(s).strip().upper() for s in (inp.get("statuses") or []) if str(s).strip()]
        phases = [str(p).strip().upper() for p in (inp.get("phases") or []) if str(p).strip()]
        industry_only = bool(inp.get("industrySponsorsOnly", False))
        require_email = bool(inp.get("requireContactEmail", False))
        only_new = bool(inp.get("onlyNew", False))
        state_store_name = str(inp.get("stateStoreName") or "clinicaltrials-seen").strip() or "clinicaltrials-seen"
        max_results = max(1, min(1000, int(inp.get("maxResults", 50))))

        seen_store = None
        seen_ncts: set[str] = set()
        if only_new:
            seen_store = await Actor.open_key_value_store(name=state_store_name)
            prev = await seen_store.get_value(SEEN_KEY)
            if isinstance(prev, list):
                seen_ncts = {str(x) for x in prev}

        final_rows: list[dict[str, Any]] = []
        local_seen: set[str] = set()
        page_token: str | None = None
        max_pages = 15 if (industry_only or phases or require_email or only_new) else 10
        page_size = min(100, max(25, max_results))

        async with httpx.AsyncClient(headers=HEADERS, timeout=22.0) as client:
            for page in range(max_pages):
                if len(final_rows) >= max_results:
                    break
                params: dict[str, Any] = {
                    "pageSize": page_size,
                    "sort": "LastUpdatePostDate:desc",
                    "countTotal": "true" if page == 0 else "false",
                }
                if condition:
                    params["query.cond"] = condition
                if intervention:
                    params["query.intr"] = intervention
                if sponsor:
                    params["query.spons"] = sponsor
                if location:
                    params["query.locn"] = location
                if statuses:
                    params["filter.overallStatus"] = ",".join(statuses)
                if page_token:
                    params["pageToken"] = page_token

                try:
                    r = await client.get(CT_URL, params=params)
                    r.raise_for_status()
                    payload = r.json()
                except Exception as exc:
                    Actor.log.warning(f"ClinicalTrials.gov fetch error (page={page}): {exc}")
                    break

                studies = payload.get("studies") or []
                if not studies:
                    break

                for raw in studies:
                    row = normalize_study(raw)
                    nct = row.get("nctId") or ""
                    if not nct or nct in local_seen or (only_new and nct in seen_ncts):
                        continue
                    local_seen.add(nct)
                    if not matches_filters(
                        row,
                        phases=phases,
                        industry_only=industry_only,
                        require_email=require_email,
                    ):
                        continue
                    final_rows.append(row)
                    if len(final_rows) >= max_results:
                        break

                page_token = payload.get("nextPageToken")
                if not page_token:
                    break

        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="study-extracted", count=len(final_rows))
            except Exception:
                pass
            if only_new and seen_store is not None:
                seen_ncts.update(r["nctId"] for r in final_rows if r.get("nctId"))
                await seen_store.set_value(SEEN_KEY, sorted(seen_ncts)[-5000:])

        with_email = sum(1 for r in final_rows if r.get("contactEmail"))
        industry_cnt = sum(1 for r in final_rows if str(r.get("sponsorClass") or "").upper() == "INDUSTRY")
        await Actor.set_value(
            "OUTPUT",
            {
                "ok": len(final_rows),
                "total": len(final_rows),
                "withContactEmail": with_email,
                "industrySponsored": industry_cnt,
                "condition": condition or None,
                "onlyNew": only_new,
            },
        )
