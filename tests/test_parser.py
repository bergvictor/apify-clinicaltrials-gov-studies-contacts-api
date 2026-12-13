from src.parser import matches_filters, normalize_study

SAMPLE = {
    "protocolSection": {
        "identificationModule": {"nctId": "NCT06487247", "briefTitle": "HEME Home Transfusion Program"},
        "statusModule": {"overallStatus": "RECRUITING", "lastUpdatePostDateStruct": {"date": "2026-10-28"}},
        "sponsorCollaboratorsModule": {
            "leadSponsor": {"name": "BioPharma Labs Inc.", "class": "INDUSTRY"},
            "collaborators": [{"name": "NCI"}],
        },
        "conditionsModule": {"conditions": ["Leukemia", "Lymphoma"]},
        "designModule": {
            "studyType": "INTERVENTIONAL",
            "phases": ["PHASE3"],
            "enrollmentInfo": {"count": 700, "type": "ESTIMATED"},
        },
        "armsInterventionsModule": {"interventions": [{"type": "DRUG", "name": "BPL-101"}]},
        "contactsLocationsModule": {
            "centralContacts": [
                {"name": "Dr. Jane Smith", "role": "CONTACT", "email": "Jane.Smith@BioPharma.com", "phone": "617-555-0100"}
            ],
            "overallOfficials": [{"name": "Dr. Jane Smith", "affiliation": "Dana-Farber"}],
            "locations": [{"city": "Boston", "state": "Massachusetts", "country": "United States"}],
        },
    }
}


def test_normalize_study():
    row = normalize_study(SAMPLE)
    assert row["nctId"] == "NCT06487247"
    assert row["sponsor"] == "BioPharma Labs Inc."
    assert row["sponsorClass"] == "INDUSTRY"
    assert row["phases"] == ["PHASE3"]
    assert row["enrollment"] == 700
    assert row["contactEmail"] == "jane.smith@biopharma.com"
    assert row["contactPhone"] == "617-555-0100"
    assert row["siteCount"] == 1
    assert row["trialUrl"] == "https://clinicaltrials.gov/study/NCT06487247"


def test_matches_filters():
    row = normalize_study(SAMPLE)
    assert matches_filters(row, phases=["PHASE3"], industry_only=True, require_email=True)
    assert not matches_filters(row, phases=["PHASE1"], industry_only=True, require_email=True)
    row["contactEmail"] = None
    assert not matches_filters(row, phases=[], industry_only=True, require_email=True)
