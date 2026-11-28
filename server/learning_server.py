
import json
from pathlib import Path

from fastmcp import FastMCP


mcp = FastMCP("Programming Learning Server")

BASE_DIR = Path(__file__).resolve().parent.parent
TOPICS_FILE = BASE_DIR / "data" / "topics.json"


def load_topics() -> list[dict]:
    """Load programming topics from the local JSON dataset."""
    with open(TOPICS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


@mcp.tool
def search_topics(query: str) -> list[dict]:
    """Search programming topics by title, summary, or key concepts."""
    search_query = query.strip().casefold()

    if not search_query:
        return []

    topics = load_topics()
    results = []

    for topic in topics:
        searchable_text = " ".join([
            topic["title"],
            topic["summary"],
            *topic["prerequisites"],
            *topic["key_concepts"]
        ]).casefold()

        if search_query in searchable_text:
            results.append({
                "id": topic["id"],
                "title": topic["title"],
                "summary": topic["summary"],
                "prerequisites": topic["prerequisites"],
                "key_concepts": topic["key_concepts"]
            })

    return results


@mcp.tool
def get_topic_details(topic_id: str) -> dict:
    """Return full information for a topic by id."""
    if not isinstance(topic_id, str) or not topic_id.strip():
        return {"error": "A valid topic id must be provided."}

    topics = load_topics()

    for topic in topics:
        if topic["id"] == topic_id.strip():
            return topic

    return {"error": f"No topic found with id: {topic_id}"}


@mcp.resource("topics://catalog")
def get_topic_catalog() -> str:
    """Return the list of available topic ids and titles."""
    topics = load_topics()

    catalog = [
        {
            "id": topic["id"],
            "title": topic["title"]
        }
        for topic in topics
    ]

    return json.dumps(catalog, indent=2, ensure_ascii=False)

@mcp.prompt()
def study_recommendation(topic_or_goal: str) -> str:
    """Generate a structured study recommendation request."""

    return f"""
I want to study: {topic_or_goal}

Please create a study recommendation that includes:

1. Recommended learning topic.
2. Prerequisites I should review first.
3. Key concepts I should understand.
4. A practical exercise to apply what I learn.
5. Common mistakes to avoid.

Use the available learning topics and their details
to make the recommendation relevant and accurate.
"""

if __name__ == "__main__":
    mcp.run()

