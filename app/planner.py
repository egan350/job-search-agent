import json

from app.llm import LocalLLM
from app.schemas import SearchPlan


class SearchPlanner:

    def __init__(self):

        self.llm = LocalLLM()

    def create_plan(
        self,
        position: str,
        location: str,
        keywords: list[str],
        remote_preference: str
    ) -> SearchPlan:

        prompt = f"""
        You are an expert job search assistant.

        Generate a search plan for finding job opportunities.

        Position: {position}
        Location: {location}
        Keywords: {keywords}
        Work preference: {remote_preference}

        Generate 5 different search queries.

        Return ONLY valid JSON using this structure:

        {{
            "position": "{position}",
            "location": "{location}",
            "keywords": {json.dumps(keywords)},
            "remote_preference": "{remote_preference}",
            "search_queries": [
                "query 1",
                "query 2"
            ]
        }}
        """

        response = self.llm.generate(prompt)

        # Extract JSON from the LLM response
        start = response.find("{")
        end = response.rfind("}") + 1

        if start == -1 or end == 0:
            raise ValueError("LLM did not return valid JSON")

        json_data = json.loads(response[start:end])

        # Validate the generated data
        return SearchPlan.model_validate(json_data)
