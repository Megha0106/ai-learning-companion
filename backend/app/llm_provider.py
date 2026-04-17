from cerebras.cloud.sdk import Cerebras
import os

client = None


def get_llm():
    global client

    if client is None:
        client = Cerebras(
            api_key=os.environ.get("CEREBRAS_API_KEY")
        )

    return client


def generate_response(prompt: str):
    client = get_llm()

    response = client.chat.completions.create(
        model="llama3.1-8b",  # fast + good
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=300,
        temperature=0.7
    )

    return response.choices[0].message.content