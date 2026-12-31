
"""
hello_harness.py

A minimal agent harness built using Python's standard library.
No external AI API or third-party dependencies.
"""

from typing import Callable
from datetime import datetime


# 1. TOOL REGISTRY

class ToolRegistry:
    def __init__(self):
        self.tools: dict[str, Callable] = {}

    def register(self, name: str, function: Callable):
        self.tools[name] = function
        print(f"[TOOL REGISTERED] {name}")

    def execute(self, name: str, **kwargs):
        if name not in self.tools:
            raise ValueError(f"Unknown tool: {name}")

        return self.tools[name](**kwargs)


# 2. SIMPLE TOOLS

def say_hello(name: str) -> str:
    return f"Hello, {name}! Welcome to Agent Harness Lab."


def get_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# 3. AGENT

class Agent:
    def __init__(self, name: str, tools: ToolRegistry):
        self.name = name
        self.tools = tools

    def decide(self, task: str):
        """A simple rule-based decision maker."""

        task = task.lower()

        if "hello" in task:
            return {
                "tool": "say_hello",
                "arguments": {"name": "Learner"}
            }

        if "time" in task:
            return {
                "tool": "get_time",
                "arguments": {}
            }

        return None


# 4. HARNESS

class Harness:
    def __init__(self, agent: Agent, max_steps: int = 5):
        self.agent = agent
        self.max_steps = max_steps
        self.history = []

    def run(self, task: str):
        print("\n========== HARNESS STARTED ==========")
        print(f"[TASK] {task}")

        for step in range(1, self.max_steps + 1):

            print(f"\n[STEP {step}] Agent thinking...")

            decision = self.agent.decide(task)

            if decision is None:
                print("[STOP] No suitable action found.")
                break

            tool_name = decision["tool"]
            arguments = decision["arguments"]

            print(f"[ACTION] Calling {tool_name}")

            result = self.agent.tools.execute(
                tool_name,
                **arguments
            )

            self.history.append({
                "step": step,
                "tool": tool_name,
                "result": result
            })

            print(f"[RESULT] {result}")

            print("[STOP] Task completed.")
            break

        print("\n========== HARNESS FINISHED ==========")


# 5. APPLICATION ENTRY POINT

def main():
    tools = ToolRegistry()

    tools.register("say_hello", say_hello)
    tools.register("get_time", get_time)

    agent = Agent(
        name="LearningAgent",
        tools=tools
    )

    harness = Harness(
        agent=agent,
        max_steps=5
    )

    task = input("Give your agent a task: ")

    harness.run(task)


if __name__ == "__main__":
    main()
