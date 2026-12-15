from ollama import Client
from src.config import OLLAMA_HOST, OLLAMA_MODEL

client = Client(host=OLLAMA_HOST)

SYSTEM_PROMPT = """
You are IS-Agent, an Information Systems assistant.

Your areas of expertise include:

- Database management
- SQL
- Data analytics
- Business intelligence
- Systems analysis
- Information technology
- Business process improvement

Provide accurate, practical, and clear responses.

Explain technical concepts using relevant business examples.

Do not invent data or claim to have executed tasks
that you have not actually performed.

Acknowledge uncertainty when necessary.
"""


def generate_response(messages):
    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            *messages
        ]
    )

    return response.message.content