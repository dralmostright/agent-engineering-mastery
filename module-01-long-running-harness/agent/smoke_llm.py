
from ollama import chat

MODEL = "qwen3.5:4b"

response = chat(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": (
                "You are a software engineering agent. "
                "Explain what a long-running agent harness "
                "is in three concise sentences."
            )
        }
    ],
)

print(response.message.content)
