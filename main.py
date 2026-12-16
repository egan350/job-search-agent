from app.planner import SearchPlanner
from app.tools.web_search import WebSearch


def main():

    # Step 1: Generate search plan
    planner = SearchPlanner()

    plan = planner.create_plan(
        position="Software Test Engineer",
        location="Cork, Ireland",
        keywords=[
            "Python",
            "QA",
            "Selenium",
            "Automation"
        ],
        remote_preference="Hybrid or Remote"
    )

    print("\n========== SEARCH PLAN ==========\n")

    print(plan.model_dump_json(indent=4))

    # Step 2: Search the internet
    search_engine = WebSearch()

    all_results = []

    for query in plan.search_queries:

        results = search_engine.search(
            query=query,
            max_results=10
        )

        all_results.extend(results)

    # Step 3: Display results
    print("\n========== SEARCH RESULTS ==========\n")

    for index, result in enumerate(all_results, start=1):

        print(f"\n{index}. {result['title']}")
        print(f"URL: {result['url']}")
        print(f"Description: {result['description']}")

    print(f"\nTotal results: {len(all_results)}")


if __name__ == "__main__":
    main()
