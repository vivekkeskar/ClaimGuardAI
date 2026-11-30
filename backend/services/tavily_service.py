from tavily import TavilyClient
from backend.config import TAVILY_API_KEY
from backend.agents.source_credibility_agent import assess_source

client = TavilyClient(api_key=TAVILY_API_KEY)

def search_web(query):

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=3
    )

    results = response["results"]

    reliable = [
        item for item in results
        if assess_source({
            **item,
            "source_type": "web"
        })["credibility"] in ["HIGH", "MEDIUM"]
    ]

    if not reliable:

        extra = client.search(
            query=query,
            search_depth="advanced",
            max_results=3,
            include_domains=[
                "nasa.gov",
                "britannica.com",
                "esa.int",
                "nature.com",
                "reuters.com",
                "bbc.com",
                "who.int",
                "nih.gov",
                "isro.gov.in"
            ]
        )

        seen = {item["url"] for item in results}

        for item in extra["results"]:
            if item["url"] not in seen:
                results.append(item)
                seen.add(item["url"])

    return results
