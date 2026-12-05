from strands import Agent, tool
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from model.load import load_model


# 1. Define a simple tool to calculate supermarket daily revenue
@tool
def calculate_daily_revenue(
    groceries: float = 0.0,
    produce: float = 0.0,
    dairy: float = 0.0,
    bakery: float = 0.0,
) -> str:
    """Calculate the total daily revenue of a supermarket from its department sales."""
    total_revenue = groceries + produce + dairy + bakery
    return f"Total Supermarket Daily Revenue: ${total_revenue:,.2f}"


# 2. Set up the AgentCore application
app = BedrockAgentCoreApp()


@app.entrypoint
async def invoke(payload, context):
    agent = Agent(
        model=load_model(),
        system_prompt="You are a helpful Supermarket Business Assistant. Use your tool to calculate daily revenue.",
        tools=[calculate_daily_revenue],
    )
    prompt = payload.get("prompt", "Hello")
    stream = agent.stream_async(prompt)
    async for event in stream:
        if not isinstance(event, dict) or "event" not in event:
            continue
        cbs = event["event"].get("contentBlockStart")
        if cbs is not None and not cbs.get("start"):
            continue
        yield event


if __name__ == "__main__":
    app.run()
