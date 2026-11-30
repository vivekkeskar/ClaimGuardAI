import json
from concurrent.futures import ThreadPoolExecutor
from backend.services.tavily_service import search_web
from backend.agents.claim_extraction_agent import extract_claims
from backend.agents.research_planner_agent import create_research_plan


def research_claim(task):

    claim = task["claim"]
    queries = task["search_queries"][:3]

    evidence = []
    seen_urls = set()
    errors = []

    with ThreadPoolExecutor(max_workers=3) as executor:

        futures = [
            executor.submit(search_web, query)
            for query in queries
        ]

        for query, future in zip(queries, futures):

            try:
                results = future.result()

                for result in results:

                    url = result.get("url", "")

                    if not url or url in seen_urls:
                        continue

                    seen_urls.add(url)

                    evidence.append({
                        "title": result.get("title", ""),
                        "url": url,
                        "content": result.get("content", ""),
                        "score": result.get("score", 0),
                        "source_type": "web"
                    })

            except Exception as e:
                errors.append({
                    "query": query,
                    "error": type(e).__name__
                })

    return {
        "claim": claim,
        "total_sources": len(evidence),
        "evidence": evidence,
        "errors": errors
    }


def conduct_web_research(research_plan):

    tasks = research_plan.get("tasks", [])

    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(research_claim, tasks))

    return {
        "total_claims": len(results),
        "total_sources": sum(
            result["total_sources"] for result in results
        ),
        "research_results": results
    }


if __name__ == "__main__":

    claim = "The Earth is flat and the Sun revolves around the Earth."

    extracted = extract_claims(claim)
    plan = create_research_plan(extracted)
    results = conduct_web_research(plan)

    print(json.dumps(results, indent=4))
