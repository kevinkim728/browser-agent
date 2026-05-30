import chainlit as cl
from agents import Runner, trace
from core_agent import browser_agent
from session import browser_session

ACTIONS = [
    cl.Action(name="Close Browser", payload={"action": "close"}, description="Close Browser Session"),
]


@cl.on_chat_start
async def start():
    await cl.Message(
        content="**Browser Agent**\n\nTell me what you want to do and I'll take care of it.\n\nExamples:\n- Find the cheapest Macbook on Google\n- Search for a Fender Stratocaster on OfferUp\n- Find the best rated sushi restaurants in Los Angeles on Yelp",
        actions=ACTIONS,
    ).send()


@cl.action_callback("Close Browser")
async def on_close_browser(action):
    await browser_session.close()
    await cl.Message(content="Browser session closed.").send()


@cl.on_message
async def on_message(message: cl.Message):
    progress = cl.Message(content="Working on it...")
    await progress.send()

    try:
        with trace("browser automation"):
            result = await Runner.run(browser_agent, message.content)
        await cl.Message(content=result.final_output, actions=ACTIONS).send()
    except Exception as e:
        await cl.Message(content=f"Something went wrong: {str(e)}", actions=ACTIONS).send()


@cl.on_chat_end
async def on_chat_end():
    await browser_session.close()
