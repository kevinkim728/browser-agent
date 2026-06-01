import chainlit as cl
from agents import Runner, trace
from agents.stream_events import RunItemStreamEvent
from agents.items import ToolCallItem
from core_agent import browser_agent
from session import browser_session

ACTIONS = [
    cl.Action(name="Close Browser", payload={"action": "close"}, description="Close Browser Session"),
    cl.Action(name="New Search", payload={"action": "new_search"}, description="Clear results and start a new search"),
]


@cl.on_chat_start
async def start():
    await cl.Message(
        content="**Browser Agent**\n\nTell me what you want to do and I'll take care of it.\n\nExamples:\n- Find the cheapest Macbook on Amazon\n- Search for a Fender Stratocaster on OfferUp\n- Find the best rated sushi restaurants in Los Angeles",
        actions=ACTIONS,
    ).send()


@cl.action_callback("Close Browser")
async def on_close_browser(action):
    await browser_session.close()
    await cl.Message(content="Browser session closed.").send()


@cl.action_callback("New Search")
async def on_new_search(action):
    await browser_session.close()
    browser_session.reset()
    await cl.Message(content="---\n**New Search** — browser closed. Send a new request to begin.").send()


@cl.on_message
async def on_message(message: cl.Message):
    progress = cl.Message(content="Working on it...")
    await progress.send()

    user_input = message.content
    if browser_session.last_extract:
        lines = []
        for item in browser_session.last_extract:
            price_str = f"${item.price}" if item.price is not None else "no price"
            url_str = item.url or "no url"
            parts = [item.title or "unknown", price_str, url_str]
            if item.location:
                parts.insert(2, item.location)
            lines.append("- " + " | ".join(parts))
        extract_context = "\n".join(lines)
        user_input = f"Previously extracted data ({len(browser_session.last_extract)} items):\n{extract_context}\n\nUser request: {message.content}"

    print(f"\n[prompt]\n{user_input}\n")
    try:
        with trace("browser automation"):
            result = Runner.run_streamed(browser_agent, user_input)
            async for event in result.stream_events():
                if isinstance(event, RunItemStreamEvent) and isinstance(event.item, ToolCallItem):
                    tool_name = event.item.tool_name or "unknown"
                    progress.content = f"Working on it... `{tool_name}`"
                    await progress.update()
        await cl.Message(content=result.final_output, actions=ACTIONS).send()
    except Exception as e:
        await cl.Message(content=f"Something went wrong: {str(e)}", actions=ACTIONS).send()


@cl.on_chat_end
async def on_chat_end():
    await browser_session.close()
