### Day 1 — Building a long-running agent harness

1. What are we building?
Imagine asking an AI agent:

"Build me a complete Todo application with 20 features."

A normal chatbot might start coding, lose track of its progress, and struggle when you start a new conversation.

We want something better.
Our architecture
Initializer agent

Creates the project specification and 20 features.
Persistent project state

features.json + progress.md + Git history.

Worker agent

Implements one feature, tests it, commits it, and records progress.
Driver

Starts fresh worker sessions until all 20 features are complete.

The important concept: the agent's memory is not the conversation history. Its memory is the project state stored in files and Git.


Build the Initializer Agent
1. Understand what the initializer does
Imagine hiring a software engineer to build a Todo application.

Before writing code, that engineer should:
- Understand the requirements.
- Break the work into manageable features.
- Define how each feature will be tested.
- Establish a way to track completed work.
Our initializer agent does exactly this.

It will create three important artifacts:
File	Responsibility
features.json	Defines all 20 features and their acceptance criteria.
progress.md	Records project progress and instructions for the next session.
README.md	Explains the application and how to run it.
Important design principle: The initializer defines the requirements. Worker agents can implement them, but cannot silently rewrite them.
2. Create the initializer prompt
Create this file:

module-01-long-running-harness/prompts/initializer.md

Paste the following:

# INITIALIZER AGENT

You are the initializer agent for a long-running
software engineering project.

Your responsibility is to prepare a Todo web application
for development across multiple independent AI sessions.

## Objective

Create a functional project foundation and define
exactly 20 independently implementable features.

## Responsibilities

1. Inspect the existing repository.
2. Define the Todo application's scope.
3. Create features.json with exactly 20 features.
4. Each feature must contain:
   - id
   - description
   - steps
   - passes (initially false)
5. Every feature must have clear acceptance criteria.
6. Create progress.md.
7. Create README.md with setup instructions.
8. Create a basic application structure.
9. Initialize Git if it is not already initialized.
10. Commit the initialization work.

## Suggested application capabilities

Include features covering:

- Creating tasks
- Viewing tasks
- Editing tasks
- Deleting tasks
- Completing tasks
- Filtering tasks
- Searching tasks
- Sorting tasks
- Task priorities
- Due dates
- Categories
- Input validation
- Persistence
- Responsive interface
- Error handling
- Empty states
- Accessibility
- Testing

You may define additional features to reach exactly 20.

## Strict constraints

- Do not implement all 20 features.
- Do not mark any feature as passing.
- Do not remove or merge requirements.
- Make features independently testable.
- Keep the application simple enough for incremental development.
- Preserve existing project files.
- Never commit secrets.

## Completion criteria

The repository must be ready for a worker agent
to implement its first feature.

Report:
- Files created
- Features defined
- Git commit hash
- Any remaining issues



3. Create the initializer Python program
Create:

module-01-long-running-harness/agent/initializer.py

Paste:

from pathlib import Path
from ollama import chat

MODEL = "qwen3.5:4b"

ROOT = Path(__file__).resolve().parents[2]
PROMPT_FILE = ROOT / "module-01-long-running-harness" / "prompts" / "initializer.md"

def main():
    prompt = PROMPT_FILE.read_text(encoding="utf-8")

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": prompt,
            },
            {
                "role": "user",
                "content": (
                    "Initialize this Todo application project. "
                    "Create the required files in the repository. "
                    "Do not merely describe what should be created."
                ),
            },
        ],
        options={
            "num_ctx": 8192,
        },
    )

    print(response.message.content)

if __name__ == "__main__":
    main()



4. An important engineering detail
There is something intentionally missing from this first implementation.

The program can ask Qwen to create files, but Qwen cannot actually write files just because we ask it to.

We will address that by giving the model a controlled filesystem tool in the next step.

This distinction is fundamental to agent engineering:
- An LLM generates decisions and instructions.
- Tools allow an agent to interact with the outside world.
- A harness controls what actions are permitted.
We should not pretend the initializer has completed its job until its files actually exist and pass validation.
Your next checkpoint
Before we add filesystem tools, create the two files above.

Run:
ls module-01-long-running-harness/prompts
ls module-01-long-running-harness/agent


You should see:
prompts/
  initializer.md

agent/
  smoke_llm.py
  initializer.py


Send me the output of those commands.

Next, we'll build a controlled file-writing tool and make the initializer actually generate features.json with exactly 20 features.

That will be our first real agentic workflow—not just an LLM responding to a prompt.