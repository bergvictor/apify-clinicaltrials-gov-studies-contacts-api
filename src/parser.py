"""Pure parsing and filter helpers for ClinicalTrials.gov API v2 studies."""
from __future__ import annotations

from typing import Any


def _collect_contacts(contacts_mod: dict[str, Any]) -> tuple[dict[str, str | None], list[dict[str, Any]]]:
    collected: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, str]] = set()

    def add(c: dict[str, Any], source: str) -> None:
        name = str(c.get("name") or "").strip() or None
        email = str(c.get("email") or "").strip().lower() or None
        phone = str(c.get("phone") or "").strip() or None
        role = str(c.get("role") or "").strip() or None
        if not (name or email or phone):
            return
        key = (email or "", name or "")
        if key in seen_keys:
            return
        seen_keys.add(key)
        collected.append({"name": name, "role": role, "email": email, "phone": phone, "source": source})

    for c in contacts_mod.get("centralContacts") or []:
        if isinstance(c, dict):
            add(c, "central")

    for loc in contacts_mod.get("locations") or []:
        if not isinstance(loc, dict):
            continue
        for c in loc.get("contacts") or []:
            if isinstance(c, dict):
                add(c, "site")
        if len(collected) >= 15:
            break

    # Prefer a central contact with email, then any contact with email, then first contact
    primary = next((c for c in collected if c["source"] == "central" and c["email"]), None)
    if not primary:
        primary = next((c for c in collected if c["email"]), None)
    if not primary and collected:
        primary = collected[0]
    return primary or {}, collected[:10]


def normalize_study(raw_study: dict[str, Any]) -> dict[str, Any]:
    ps = raw_study.get("protocolSection") or {}
    ident = ps.get("identificationModule") or {}
    status_mod = ps.get("statusModule") or {}
    sponsor_mod = ps.get("sponsorCollaboratorsModule") or {}
    desc_mod = ps.get("descriptionModule") or {}
    cond_mod = ps.get("conditionsModule") or {}
    design_mod = ps.get("designModule") or {}
    arms_mod = ps.get("armsInterventionsModule") or {}
    elig_mod = ps.get("eligibilityModule") or {}
    contacts_mod = ps.get("contactsLocationsModule") or {}

    nct_id = str(ident.get("nctId") or "").strip()
    lead_sponsor = sponsor_mod.get("leadSponsor") or {}
    collaborators = [
        str(c.get("name") or "").strip()
        for c in (sponsor_mod.get("collaborators") or [])
        if isinstance(c, dict) and c.get("name")
    ]

    interventions = []
    for iv in arms_mod.get("interventions") or []:
        if not isinstance(iv, dict):
            continue
        name = str(iv.get("name") or "").strip()
        itype = str(iv.get("type") or "").strip()
        if name:
            interventions.append(f"{itype}: {name}" if itype else name)

    officials = contacts_mod.get("overallOfficials") or []
    pi = next((o for o in officials if isinstance(o, dict) and o.get("name")), None)
    resp_party = sponsor_mod.get("responsibleParty") or {}
    pi_name = (pi.get("name") if pi else None) or resp_party.get("investigatorFullName")
    pi_affil = (pi.get("affiliation") if pi else None) or resp_party.get("investigatorAffiliation")

    primary_contact, all_contacts = _collect_contacts(contacts_mod)
    locations = contacts_mod.get("locations") or []
    countries: list[str] = []
    cities: list[str] = []
    for loc in locations:
        if not isinstance(loc, dict):
            continue
        ctry = str(loc.get("country") or "").strip()
        city = str(loc.get("city") or "").strip()
        state = str(loc.get("state") or "").strip()
        if ctry and ctry not in countries:
            countries.append(ctry)
        if city:
            label = f"{city}, {state}" if state else city
            if label not in cities and len(cities) < 10:
                cities.append(label)

    enrollment_info = design_mod.get("enrollmentInfo") or {}
    phases = [str(p).strip() for p in (design_mod.get("phases") or []) if str(p).strip()]

    return {
        "nctId": nct_id,
        "briefTitle": str(ident.get("briefTitle") or "").strip(),
        "officialTitle": str(ident.get("officialTitle") or "").strip() or None,
        "status": str(status_mod.get("overallStatus") or "").strip() or None,
        "studyType": str(design_mod.get("studyType") or "").strip() or None,
        "phases": phases,
        "enrollment": enrollment_info.get("count"),
        "enrollmentType": enrollment_info.get("type"),
        "sponsor": str(lead_sponsor.get("name") or "").strip() or None,
        "sponsorClass": str(lead_sponsor.get("class") or "").strip() or None,
        "collaborators": collaborators[:10],
        "conditions": [str(c).strip() for c in (cond_mod.get("conditions") or []) if str(c).strip()][:10],
        "interventions": interventions[:10],
        "principalInvestigator": str(pi_name).strip() if pi_name else None,
        "piAffiliation": str(pi_affil).strip() if pi_affil else None,
        "contactName": primary_contact.get("name"),
        "contactEmail": primary_contact.get("email"),
        "contactPhone": primary_contact.get("phone"),
        "allContacts": all_contacts,
        "siteCount": len(locations),
        "countries": countries[:15],
        "sampleCities": cities,
        "sex": elig_mod.get("sex"),
        "minimumAge": elig_mod.get("minimumAge"),
        "maximumAge": elig_mod.get("maximumAge"),
        "startDate": (status_mod.get("startDateStruct") or {}).get("date"),
        "primaryCompletionDate": (status_mod.get("primaryCompletionDateStruct") or {}).get("date"),
        "lastUpdatePostDate": (status_mod.get("lastUpdatePostDateStruct") or {}).get("date"),
        "briefSummary": str(desc_mod.get("briefSummary") or "").strip()[:2000] or None,
        "trialUrl": f"https://clinicaltrials.gov/study/{nct_id}" if nct_id else None,
    }


def matches_filters(
    row: dict[str, Any],
    *,
    phases: list[str],
    industry_only: bool,
    require_email: bool,
) -> bool:
    if industry_only and str(row.get("sponsorClass") or "").upper() != "INDUSTRY":
        return False
    if require_email and not row.get("contactEmail"):
        return False
    if phases:
        want = {p.upper() for p in phases}
        have = {p.upper() for p in (row.get("phases") or [])}
        if not (want & have):
            return False
    return True
