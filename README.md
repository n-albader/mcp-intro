# MCP Servers in Python

## Description

This project demonstrates how to build and use a Model Context Protocol (MCP) server with Python and FastMCP.

The server provides programming learning topics from a local JSON dataset. An MCP client can search for topics, retrieve complete topic information, and read a catalog resource.

A simple agent-like application connects to the MCP server and generates student-friendly study guides using the returned data.

## MCP Architecture Summary

Model Context Protocol (MCP) is an open protocol that allows AI applications to communicate with external tools and data sources through a standardized interface.

The main components are:

- **Host:** The application where the AI assistant or agent operates.
- **MCP Client:** Establishes and manages the connection between the host and an MCP server.
- **MCP Server:** Exposes tools and resources to the client.
- **Tools:** Functions that perform operations or computations.
- **Resources:** Read-only data that clients can retrieve.

In this project:

1. The agent receives a student's question.
2. The MCP client connects to the Programming Learning Server.
3. The server exposes topic search and detail retrieval tools.
4. The server reads information from the local JSON dataset.
5. The agent formats the returned information into a study guide.

The project uses STDIO transport for local communication.

## Requirements

- Python 3.10 or later.
- pip.
- FastMCP.
- A terminal.

The project was developed and tested with:

- Python 3.15.2
- FastMCP 4.2.6

## Setup

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## How to Run the Server

Start the MCP server:

```bash
python server/learning_server.py
```

The server uses STDIO transport by default.

It exposes two tools and one read-only resource.

Press `Ctrl+C` to stop the standalone server.

**Note:** When using the MCP client or agent, the server process is started automatically. You do not need to start a separate server process for those commands.

## How to Test the Server

Run the MCP client:

```bash
python client/mcp_client.py
```

The client connects to the server using FastMCP Client and STDIO transport.

The test verifies:

- Available MCP tools.
- `search_topics` with a valid query.
- `get_topic_details` with a valid topic ID.
- Reading the `topics://catalog` resource.
- Handling an unknown topic ID.

The tests confirmed that both tools and the resource work through MCP communication.

## How to Run the Agent

Run the agent with a programming question:

```bash
python client/agent.py "I want to study Python decorators. What should I review first?"
```

The agent:

1. Receives the student's question.
2. Connects to the MCP server.
3. Calls `search_topics` to find relevant topics.
4. Calls `get_topic_details` to retrieve complete information.
5. Generates a student-facing study guide.
6. Saves the response to:

```text
output/sample_agent_response.md
```

The agent uses deterministic Python code to format the response. It does not require an LLM or an external API key.

To inspect the generated response:

```bash
cat output/sample_agent_response.md
```

## Available Tools

### 1. search_topics

Searches the local programming topic dataset.

**Input:**

- `query` (string): Search text.

**Searches within:**

- Topic titles.
- Topic summaries.
- Prerequisites.
- Key concepts.

**Output:**

Returns matching topics with:

- `id`
- `title`
- `summary`
- `prerequisites`
- `key_concepts`

Returns an empty list when no matching topic is found.

### 2. get_topic_details

Retrieves the complete information for a topic using its unique ID.

**Input:**

- `topic_id` (string): The topic identifier.

**Output:**

Returns all topic information, including:

- `id`
- `title`
- `summary`
- `prerequisites`
- `key_concepts`
- `common_mistakes`
- `practice_idea`

Returns a clear error message when the topic ID is invalid or does not exist.

## Available Resources

### topics://catalog

A read-only MCP resource that provides a compact catalog of available programming topics.

It returns a JSON string containing:

- Topic IDs.
- Topic titles.

The resource does not modify the dataset.

### Available Topics

The local dataset currently contains five topics:

1. Python Decorators (`python-decorators`)
2. Python Functions (`python-functions`)
3. Object-Oriented Programming (`object-oriented-programming`)
4. REST APIs (`rest-apis`)
5. SQL Basics (`sql-basics`)

## Available Prompts

The MCP server exposes one reusable prompt:

| Prompt | Input | Description |
|---|---|---|
| `study_recommendation` | `topic_or_goal` | Generates a structured study recommendation request for a student. |

### Example

```python
prompt_result = await client.get_prompt(
    "study_recommendation",
    {"topic_or_goal": "Python decorators"}
)
```

The prompt generates a structured request covering:

- Recommended learning topic.
- Prerequisites.
- Key concepts.
- Practical exercise.
- Common mistakes to avoid.

The prompt can be used by an AI agent to generate a study recommendation.


## Third-Party MCP Server Review

### Selected Server

**Everything MCP Server**

Repository:

https://github.com/modelcontextprotocol/servers/tree/main/src/everything

The Everything MCP Server is an official MCP reference and testing server. It demonstrates different MCP capabilities.

### 1. Purpose

It helps developers test MCP clients and understand how MCP tools, resources, prompts, and other protocol features work.

### 2. Deployment Type

It runs locally using Node.js and supports STDIO transport. It also supports Streamable HTTP transport.

### 3. Tools and Resources

Examples of exposed tools include:

- `echo`: Returns the provided message.
- `get-sum`: Calculates the sum of two numbers.
- `get-env`: Returns environment variable information.
- `get-tiny-image`: Returns a small image.
- `gzip-file-as-resource`: Fetches and compresses data.
- `get-resource-links`: Returns resource links.

It also provides text resources, blob resources, static documents, resource collections, and example prompts.

### 4. Permissions and Credentials

- Requires Node.js 24 or later.
- Basic functionality does not require personal account credentials or API keys.
- Runs with the permissions of the local process.
- Some tools may require network access.
- The `get-env` tool can inspect environment variables. Sensitive values are masked by default.

### 5. Security Risk

The `get-env` tool may expose sensitive environment variable values if the `GET_ENV_INCLUDE_SECRETS` option is enabled.

Network-fetching functionality may also introduce risks if access to external URLs is not restricted.

### 6. Safety Measures

Before using this server, I would:

- Review the available tools and resources.
- Avoid calling `get-env` during normal operation.
- Never enable `GET_ENV_INCLUDE_SECRETS`.
- Run the server with limited permissions.
- Restrict network access to trusted destinations.
- Review and pin the package version before installation.

### 7. Review Method

This review was performed by inspecting the official repository documentation and configuration examples.

The third-party server was not installed or executed as part of this review.

## Example Output

**Student question:**

"I want to study Python decorators. What should I review first?"

**Recommended Topic:**

Python Decorators

**Why This Topic Is Relevant:**

Decorators are functions that modify or extend the behavior of other functions without changing their original code.

**Prerequisites:**

- Python Functions
- Higher-Order Functions
- Python Scope

**Key Concepts:**

- First-Class Functions
- Higher-Order Functions
- Wrapper Functions
- The @ Syntax

**Practice Idea:**

Create a decorator that
