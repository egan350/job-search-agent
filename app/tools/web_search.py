import os

from ddgs import DDGS
from dotenv import load_dotenv


load_dotenv()


class WebSearch:

    def search(self, query: str, max_results: int = 10):

        backend = os.getenv("SEARCH_BACKEND", "auto")

        print(f"\nSearching: {query}")
        print(f"Backend: {backend}")

        try:
            with DDGS() as ddgs:

                results = ddgs.text(
                    query,
                    region="ie-en",
                    max_results=max_results,
                    backend=backend
                )

                jobs = []

                for result in results:

                    jobs.append({
                        "title": result.get("title"),
                        "url": result.get("href"),
                        "description": result.get("body")
                    })

                print(f"Found {len(jobs)} results.")

                return jobs

        except Exception as error:

            print(f"Search error: {error}")

            return []