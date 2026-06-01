# Browser Agent

A web-based chat interface for automating browser interactions using natural language. Type a command like "Find the cheapest MacBook on Amazon" and an AI agent controls a real browser to complete it.

**[Watch the demo](https://drive.google.com/file/d/1fr7Td3-7IL02plEryfs3EgH2mwp1S_qM/view?usp=sharing)** | **[Try the interactive demo](https://huggingface.co/spaces/kevinkim728/browser-agent-demo)**

## Overview

Built on top of Stagehand's AI-native browser automation, the agent can navigate websites, click elements, type inputs, and extract structured data — all driven by natural language instructions through a Chainlit chat UI.

**Key Features:**
- **Structured feedback** — every tool returns an `ExecutionAction` with success state, page change detection, and execution details so the agent always knows what happened
- **Observe before act** — agent scans for elements before interacting, using exact descriptions to target the right element every time
- **Structured extraction** — pulls titles, prices, ratings, URLs, and locations into typed Pydantic models
- **Follow-up queries** — previously extracted data is persisted so you can ask follow-up questions ("show me the cheapest ones") without re-searching
- **Recovery strategies** — multi-step fallback when actions fail: rephrase → observe → screenshot → report

## Stack

- **[Chainlit](https://chainlit.io)** — web chat UI
- **[OpenAI Agents](https://github.com/openai/openai-agents-python)** — AI agent framework
- **[Stagehand](https://github.com/browserbase/stagehand)** — AI-native browser automation (wraps Playwright)
- **[Pydantic](https://docs.pydantic.dev)** — structured data models

## Installation

Requirements:
- Python 3.12+
- OpenAI API key
- [uv](https://docs.astral.sh/uv/) package manager

```bash
git clone <repository-url>
cd browser_agent_v2
uv sync
```

Create a `.env` file:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

```bash
chainlit run main.py
```

Open `http://localhost:8000` and start giving commands.

**Example prompts:**
- Find the cheapest MacBook on Amazon
- Search for a Fender Stratocaster on OfferUp
- Find the best rated sushi restaurants in Los Angeles
- What's the most expensive item on that list?

The last example works without a new browser search — the agent answers from previously extracted data.

## Project Structure

```
browser_agent_v2/
├── main.py             # Chainlit UI and message handling
├── core_agent.py       # Agent definition and instructions
├── browser_tools.py    # Tools the agent can call
├── session.py          # Stagehand browser session manager
├── classes.py          # Pydantic data models
└── tests/              # Integration tests
```

## How It Works

1. User sends a message in the Chainlit UI
2. If previous extract data exists, it's injected into the prompt for follow-up handling
3. OpenAI agent decides which tools to call based on the task
4. Tools use a shared `BrowserSession` to control a real browser via Stagehand
5. Each tool returns a structured `ExecutionAction` with feedback
6. Agent reads the result and decides the next step
7. Final answer is sent back to the chat

## Data Models

**`ExecutionAction`** — returned by every tool:
- `success` — did the action work
- `page_changed` — did the URL change after the action
- `execution_details` — what specifically happened
- `observe_results` — element descriptions from `observe_page`
- `extract_data` — structured items from `extract_page`

**`ExtractedItem`** — one result from `extract_page`:
- `title`, `price`, `rating`, `location`, `url`, `description`, `additional_info`

## Limitations

- Some sites (Airbnb, Google) limit what data is exposed in the accessibility tree, which can affect extraction completeness
- Complex authentication flows may require manual intervention
- Requires an active internet connection and OpenAI API access
