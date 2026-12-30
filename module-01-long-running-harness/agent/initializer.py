
from pathlib import Path
from ollama import chat

from tools import TOOLS, AVAILABLE_FUNCTIONS

MODEL = "qwen3.5:4b"
MAX_TURNS = 20

ROOT = Path(__file__).resolve().parents[2]

PROMPT_FILE = (
    ROOT
    / "module-01-long-running-harness"
    / "prompts"
    / "initializer.md"
)

def main():
    prompt = PROMPT_FILE.read_text(encoding="utf-8")

    messages = [
        {
            "role": "system",
            "content": prompt
            + "\n\nYou have access to Python tools. "
              "Use them to inspect and initialize the project. "
              "Do not claim a file was created unless write_file "
              "successfully reports it."
        },
        {
            "role": "user",
            "content": (
                "Inspect the existing files first. Create exactly "
                "20 features in "
                "module-01-long-running-harness/features.json. "
                "Create progress tracking in "
                "module-01-long-running-harness/progress.md. "
                "Create the root README.md. "
                "Do not implement the 20 features. "
                "Use the exact paths specified."
            ),
        },
    ]

    for turn in range(MAX_TURNS):
        print(f"\n--- Agent turn {turn + 1} ---")

        response = chat(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            options={"num_ctx": 8192},
        )

        messages.append(response.message)

        tool_calls = response.message.tool_calls or []

        if not tool_calls:
            print("\n--- Agent final response ---")
            print(response.message.content)
            break

        for tool_call in tool_calls:
            name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"\nTool requested: {name}")
            print(f"Arguments: {arguments}")

            function = AVAILABLE_FUNCTIONS.get(name)

            if function is None:
                result = f"Error: Unknown tool {name}"
            else:
                try:
                    result = function(**arguments)
                except Exception as error:
                    result = f"Tool execution error: {error}"

            print(f"Tool result: {result[:500]}")

            messages.append({
                "role": "tool",
                "name": name,
                "content": str(result),
            })

    else:
        print("Agent stopped: maximum turn limit reached.")


if __name__ == "__main__":
    main()
