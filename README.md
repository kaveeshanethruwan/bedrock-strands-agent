# Bedrock-strands-agent

A simple AI agent built using `strands` and `bedrock-agentcore`. This agent is designed to demonstrate basic agent functionality, capable of performing HTTP requests and processing user prompts.

## Features

- **Bedrock Agent Core Integration**: Leverages `bedrock_agentcore.runtime` for application lifecycle management.
- **Strands Framework**: Uses `strands.Agent` for defining agent behavior.
- **Tools**: Equipped with the `http_request` tool to interact with external web resources.
- **REST Interface**: Exposes a standard invocation endpoint on port 8080.

## Prerequisites

- Python 3.14+
- `pip`
- `agentcore` CLI (optional, for deployment)

## Installation

1.  **Clone or navigate to the project directory.**

2.  **Create and activate a virtual environment:**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Local Development

1.  Start the agent locally:

    ```bash
    python my-agent.py
    ```

    The server will start on `http://localhost:8080`.

2.  **Invoke the agent:**
    The agent accepts a JSON payload with a `prompt` key. You can test it using `curl` or any API client.

    Example payload:

    ```json
    {
      "prompt": "What is the status of google.com?"
    }
    ```

### Deployment

This project includes a `deploy.sh` script to assist with packaging and deployment using `agentcore`.

1.  **Configure (Package)**:
    Generates the necessary Dockerfile and configuration for deployment.

    ```bash
    agentcore configure --entrypoint my-agent.py
    ```

2.  **Launch**:
    Deploys the agent using `agentcore`.
    ```bash
    agentcore launch
    ```

## Project Structure

- `my-agent.py`: The main application file. Defines the `BedrockAgentCoreApp`, the `strands.Agent` configuration, and the invocation entry point.
- `deploy.sh`: Helper script containing `agentcore` commands for configuration and launching.
- `requirements.txt`: List of Python dependencies.
