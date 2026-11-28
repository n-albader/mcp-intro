
import asyncio
import re
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "output" / "sample_agent_response.md"

transport = StdioTransport(
    command=sys.executable,
    args=["server/learning_server.py"],
    cwd=str(PROJECT_ROOT),
)

client = Client(transport)


def extract_search_terms(question: str) -> list[str]:
    """Extract useful words from the student's question."""
    stop_words = {
        "i", "want", "to", "study", "learn", "about", "what",
        "should", "review", "first", "how", "can", "the",
        "a", "an", "is", "are", "do", "does", "my", "for",
        "please", "explain", "teach", "me"
    }

    words = re.findall(r"[a-zA-Z][a-zA-Z-]*", question.lower())

    terms = [
        word for word in words
        if word not in stop_words and len(word) > 2
    ]

    # Search more specific words first.
    return sorted(set(terms), key=len, reverse=True)


async def search_for_topic(question: str) -> list[dict]:
    """Search topics through the MCP server."""
    result = await client.call_tool(
        "search_topics",
        {"query": question}
    )

    topics = result.data or []

    if topics:
        return topics

    # If the complete question does not match,
    # search using individual meaningful words.
    found_topics = {}

    for term in extract_search_terms(question):
        result = await client.call_tool(
            "search_topics",
            {"query": term}
        )

        for topic in result.data or []:
            found_topics[topic["id"]] = topic

    return list(found_topics.values())


def format_list(items: list) -> str:
    """Format a list as Markdown bullet points."""
    if not items:
        return "- Not available"

    return "\n".join(f"- {item}" for item in items)


async def generate_response(question: str) -> str:
    """Generate a student-facing answer using MCP topic data."""
    async with client:
        topics = await search_for_topic(question)

        if not topics:
            return (
                "# Study Guide\n\n"
                f"**Your question:** {question}\n\n"
                "No matching programming topic was found in the "
                "available topic catalog. Try using a more specific "
                "topic name."
            )

        # Select the first matching topic.
        selected_topic = topics[0]

        details_result = await client.call_tool(
            "get_topic_details",
            {"topic_id": selected_topic["id"]}
        )

        topic = details_result.data

        if not isinstance(topic, dict) or "error" in topic:
            return (
                "# Study Guide\n\n"
                "The topic was found in the search results, but its "
                "full details could not be retrieved."
            )

        return f"""# Study Guide: {topic['title']}

**Your question:** {question}

## Recommended Topic

{topic['title']}

## Why This Topic Is Relevant

{topic['summary']}

## Prerequisites

{format_list(topic.get('prerequisites', []))}

## Key Concepts

{format_list(topic.get('key_concepts', []))}

## Practice Idea

{topic.get('practice_idea', 'Not available')}

## Common Mistakes to Avoid

{format_list(topic.get('common_mistakes', []))}
"""


async def main():
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
    else:
        question = input("Enter your programming question: ").strip()

    if not question:
        print("Please provide a question or topic.")
        return

    print("\nConnecting to the MCP server...")

    response = await generate_response(question)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(response, encoding="utf-8")

    print("\n=== Agent Response ===\n")
    print(response)

    print(f"\nResponse saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())

