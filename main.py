import os

from dotenv import load_dotenv

from app.planner import SearchPlanner
from app.tools.web_search import WebSearch


def main():

    load_dotenv()

    planner = SearchPlanner()

    position = os.getenv("JOB_POSITION")
    location = os.getenv("JOB_LOCATION")

    keywords = [
        keyword.strip()
        for keyword in os.getenv("JOB_KEYWORDS", "").split(",")
        if keyword.strip()
    ]

    remote_preference = os.getenv("JOB_REMOTE_PREFERENCE")

    plan = planner.create_plan(
        position=position,
        location=location,
        keywords=keywords,
        remote_preference=remote_preference
    )

    print("\n========== SEARCH PLAN ==========\n")
    print(plan.model_dump_json(indent=4))

    search_engine = WebSearch()
    all_results = []

    for query in plan.search_queries:

        results = search_engine.search(
            query=query,
            max_results=10
        )

        all_results.extend(results)

    print("\n========== SEARCH RESULTS ==========\n")

    for index, result in enumerate(all_results, start=1):
        print(f"\n{index}. {result['title']}")
        print(f"URL: {result['url']}")
        print(f"Description: {result['description']}")

    print(f"\nTotal results: {len(all_results)}")


if __name__ == "__main__":
    main()