## MCP Architecture Summary

### What is MCP?

Model Context Protocol (MCP) is a standard protocol that allows AI applications to connect to external tools and data sources in a structured way. It makes integrations easier by providing a common communication method between AI applications and external services.

### MCP Host

The MCP Host is the main AI application that manages the interaction with the user. It coordinates AI operations and manages connections to MCP servers through MCP clients.

An example is an AI agent that helps students learn programming.

### MCP Client

The MCP Client is the component responsible for communicating with a specific MCP server. It sends requests, receives responses, and handles the communication with that server.

An MCP Host can connect to multiple MCP servers by creating a separate MCP client for each server.

### MCP Server

The MCP Server is a program that provides external capabilities to AI applications. It exposes tools and resources that clients can discover and use.

In this project, the server provides programming topics and learning activities.

### MCP Tools

Tools are functions that an AI application can call to perform specific operations.

Examples in this project include:
- Searching for programming topics.
- Retrieving details about a specific topic.
- Suggesting practice activities.

### MCP Resources

Resources provide data that clients can read and use as context.

For example, this project provides a read-only topic catalog containing the available programming topics.

### Why Should a Server Expose Only Necessary Capabilities?

A server should expose only the capabilities required for its purpose. This reduces unnecessary access, limits potential security risks, and makes the server easier to maintain and understand.

### Practical Example

When a student asks, "What should I learn before studying Python decorators?":

1. The MCP Host receives the student's question.
2. The MCP Client communicates with the Programming Learning MCP Server.
3. The server provides relevant topic information through its tools or resources.
4. The Host uses the returned information to generate a helpful response for the student.

## Running the MCP Server

### Requirements

- Python 3.10 or higher
- FastMCP

### Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Start the Server

Run the following command from the project root:

```bash
python server/learning_server.py
```

The server uses the default STDIO transport and waits for MCP client connections.

## Available MCP Tools

### search_topics

Searches the local programming topic dataset using a text query.

**Input:**
- `query` (string): The keyword or phrase to search for.

**Search fields:**
- Topic title
- Topic summary
- Prerequisites
- Key concepts

**Output:**

Returns a list of matching topics containing:
- `id`
- `title`
- `summary`
- `prerequisites`
- `key_concepts`

If no matching topics are found, the tool returns an empty list.

**Example:**

```text
search_topics(query="decorators")
```

The tool reads its data from `data/topics.json`.

### 2. get_topic_details

Retrieves the complete information for a programming topic using its unique ID.

**Input:**
- `topic_id` (string): The unique ID of the topic.

**Output:**
- Returns the full topic information if the ID exists.
- Returns an error message if the topic ID is invalid or not found.


## Available MCP Resources

### topics://catalog

A read-only resource that provides a compact catalog of available programming topics.

**Returns:**
- Topic IDs
- Topic titles

The resource returns the catalog as a JSON string and does not modify the dataset.


## Testing the MCP Server

The MCP server is tested using the FastMCP Python Client over STDIO transport.

Run the client:

```bash
python client/mcp_client.py
```

The client verifies:

- Lists available MCP tools.
- Calls `search_topics` with a valid query.
- Calls `get_topic_details` with a valid topic ID.
- Reads the `topics://catalog` resource.
- Tests an unknown topic ID.

The client automatically starts and manages the server process.


### Sample Test Results

**Available MCP Tools:**
- search_topics
- get_topic_details

**Search Test:**

Input:
```json
{"query": "decorators"}
```

Result: Python Decorators was successfully found.

**Topic Details Test:**

Input:
```json
{"topic_id": "python-decorators"}
```

Result: Full topic information was returned, including prerequisites, key concepts, common mistakes, and practice idea.

**Catalog Resource:**

URI: `topics://catalog`

Result: Successfully returned all 5 topic IDs and titles.

**Invalid Topic Test:**

Input:
```json
{"topic_id": "unknown-topic"}
```

Result:
```json
{"error": "No topic found with id: unknown-topic"}
```

All MCP client tests completed successfully using STDIO transport.


## Simple MCP Agent

The project includes a deterministic agent-like client that consumes
the MCP server through FastMCP Client using STDIO transport.

The agent:

1. Receives a student question or programming topic.
2. Calls `search_topics` through MCP.
3. Calls `get_topic_details` through MCP.
4. Generates a student-facing study guide using the returned data.
5. Saves the response to `output/sample_agent_response.md`.

### Run the Agent

```bash
python client/agent.py "I want to study Python decorators. What should I review first?"
```

The MCP server is started automatically by the client.

### Sample Output

See `output/sample_agent_response.md` for an example
of a generated student-facing study guide.

The agent does not import server functions directly.
All topic information is retrieved through MCP.

## Third-Party MCP Server Review

### Selected Server

**Everything MCP Server**

Repository: https://github.com/modelcontextprotocol/servers/tree/main/src/everything

The Everything MCP Server is an official MCP reference and testing server. It demonstrates different MCP capabilities, including tools, resources, prompts, and protocol features.

### 1. Server Purpose

The server is designed to help developers test MCP clients and understand how MCP features work. It is mainly an educational and testing implementation rather than a production service.

### 2. Deployment Type

The server runs locally by default using Node.js and STDIO transport.

It also supports Streamable HTTP transport for clients that connect through an HTTP endpoint.

### 3. Exposed Tools and Resources

Examples of exposed tools:

- `echo`: Returns the provided message.
- `get-sum`: Calculates the sum of two numbers.
- `get-env`: Returns environment variable information.
- `get-tiny-image`: Returns a small image.
- `gzip-file-as-resource`: Fetches and compresses data.

Examples of exposed resources:

- Dynamic text resources.
- Dynamic blob resources.
- Static documentation resources.
- Resource collections.

The server also provides example prompts such as `simple-prompt` and `args-prompt`.

### 4. Required Permissions and Credentials

- Requires Node.js 24 or later.
- Basic operation does not require personal account credentials or API keys.
- Runs with the permissions of the local process.
- Some tools require network access.
- The `get-env` tool can inspect environment variables. Credential-like values are masked by default.

### 5. Security Risk

The `get-env` tool may expose sensitive environment variable values if the `GET_ENV_INCLUDE_SECRETS` option is enabled.

The URL-fetching functionality may also introduce network security risks if access is not properly restricted.

### 6. Safety Measures

Before using this server, I would:

- Review the available tools and resources.
- Avoid calling `get-env` during normal operation.
- Never enable `GET_ENV_INCLUDE_SECRETS`.
- Run the server with limited permissions.
- Restrict network access to trusted destinations.
- Review and pin the package version before installation.

### 7. Documentation Reviewed

- Official server README.
- Server features documentation.
- Server startup and transport documentation.

This review was performed by inspecting the official documentation. The third-party server was not installed or executed as part of this review.


