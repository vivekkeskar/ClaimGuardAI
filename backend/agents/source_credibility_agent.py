import json
from urllib.parse import urlparse


def assess_source(evidence):

    source_type = evidence.get("source_type", "")
    url = evidence.get("url", "")

    domain = urlparse(url).hostname or ""
    domain = domain.lower()

    if source_type == "document":

        credibility = "UNVERIFIED"
        category = "Local Document"
        reason = "Document provenance has not been independently verified."

    elif domain.endswith((".gov", ".gov.in", ".gov.uk")):

        credibility = "HIGH"
        category = "Government"
        reason = "Recognized government domain."

    elif domain.endswith((".edu", ".ac.in", ".ac.uk")):

        credibility = "HIGH"
        category = "Academic"
        reason = "Recognized academic domain."

    elif any(
        domain == site or domain.endswith("." + site)
        for site in [
            "nature.com",
            "springer.com",
            "sciencedirect.com",
            "esa.int"
        ]
    ):

        credibility = "HIGH"
        category = "Scientific Publisher or Institution"
        reason = "Recognized scientific publisher or institution."

    elif any(
        domain == site or domain.endswith("." + site)
        for site in [
            "reuters.com",
            "bbc.com",
            "bbc.co.uk",
            "apnews.com",
            "britannica.com"
        ]
    ):

        credibility = "MEDIUM"
        category = "Established Publisher"
        reason = "Established editorial or reference publisher."

    elif any(
        domain == site or domain.endswith("." + site)
        for site in [
            "facebook.com",
            "quora.com",
            "reddit.com",
            "youtube.com",
            "instagram.com",
            "x.com"
        ]
    ):

        credibility = "LOW"
        category = "User Generated Content"
        reason = "Content may be published without independent review."

    else:

        credibility = "UNVERIFIED"
        category = "Unknown Source"
        reason = "Source reliability requires further investigation."

    return {
        **evidence,
        "domain": domain,
        "source_category": category,
        "credibility": credibility,
        "credibility_reason": reason
    }


def evaluate_source_credibility(verification_results):

    results = []

    for result in verification_results.get(
        "verification_results", []
    ):

        assessed_evidence = [
            assess_source(evidence)
            for evidence in result.get(
                "verified_evidence", []
            )
        ]

        results.append({
            "claim": result["claim"],
            "assessed_evidence": assessed_evidence
        })

    return {
        "total_claims": len(results),
        "credibility_results": results
    }


if __name__ == "__main__":

    sources = [
        {
            "title": "NASA Earth Research",
            "url": "https://www.nasa.gov",
            "source_type": "web"
        },
        {
            "title": "Princeton University",
            "url": "https://www.princeton.edu",
            "source_type": "web"
        },
        {
            "title": "Quora Discussion",
            "url": "https://www.quora.com",
            "source_type": "web"
        },
        {
            "title": "astronomy.txt",
            "source_type": "document"
        }
    ]

    for source in sources:
        print(json.dumps(assess_source(source), indent=4))
