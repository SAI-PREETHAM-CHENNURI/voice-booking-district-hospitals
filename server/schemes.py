"""
Indicative Ayushman Bharat coverage check for OPD visits.
The hospital and state rules are the source of truth; staff confirm every answer.
"""

KNOWN_SCHEMES = {"ayushman bharat", "pm-jay"}

# Fixed mapping. Do not add rules beyond this.
VISIT_COVERAGE = {
    "consultation": "partly covered",
    "tests": "partly covered",
    "medicines": "not covered",
}

CONFIRM_NOTE = "This is indicative only. Hospital staff will confirm."


def check_scheme_coverage(scheme: str, visit_type: str) -> dict:
    """Return the indicative coverage status for a scheme and visit type."""
    if (scheme or "").strip().lower() not in KNOWN_SCHEMES:
        return {
            "status": "not covered",
            "message": f"No known scheme called '{scheme}'. {CONFIRM_NOTE}",
        }

    visit = (visit_type or "").strip().lower()
    status = VISIT_COVERAGE.get(visit, "not covered")
    return {
        "status": status,
        "message": f"{visit} is {status} under Ayushman Bharat. {CONFIRM_NOTE}",
    }
