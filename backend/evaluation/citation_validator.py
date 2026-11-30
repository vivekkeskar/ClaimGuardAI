from urllib.parse import urlparse


def validate_citations(result):
    total = 0
    valid = 0

    evidence_map = {
        item["claim"]: {
            e["evidence_id"]: e
            for e in item.get("assessed_evidence", [])
        }
        for item in result.get(
            "credibility_results", {}
        ).get("credibility_results", [])
    }

    for verdict in result.get(
        "final_verdicts", {}
    ).get("verdicts", []):

        evidence = evidence_map.get(verdict["claim"], {})

        for citation in verdict.get("citations", []):
            total += 1

            source = evidence.get(citation.get("evidence_id"))

            if not source:
                continue

            url = citation.get("url") or ""
            parsed = urlparse(url)

            if (
                parsed.scheme in ["http", "https"]
                and parsed.hostname
                and url == source.get("url")
                and citation.get("title") == source.get("title")
                and citation.get("stance") == source.get("stance")
            ):
                valid += 1

    return {
        "total_citations": total,
        "valid_citations": valid,
        "invalid_citations": total - valid,
        "citation_validity": round(valid / total, 4)
        if total else None
    }
