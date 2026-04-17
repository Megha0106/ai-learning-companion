from app.llm_provider import generate_response
from app.agent.tools_config import TOOLS


def run_agent(query: str):

    tool_descriptions = "\n".join(
        [f"{tool['name']}: {tool['description']}" for tool in TOOLS]
    )

    prompt = f"""
    You are an AI agent.

    Available tools:
    {tool_descriptions}

    User query:
    {query}

    Return ONLY JSON in format:
    {{
        "tool": "<tool_name>",
        "input": "<clean input>"
    }}
    """

    decision = generate_response(prompt)
    print("LLM decision:",decision)

    import json

    try:
        parsed = json.loads(decision)
        tool_name = parsed["tool"]
        tool_input = parsed["input"]

        for tool in TOOLS:
            if tool["name"] == tool_name:
                return tool["function"](tool_input)

    except:
        return "Error understanding request."

    return "No valid tool found."