# agent.py

"""
Agent = orchestration layer that manages interaction between user, LLM, and external systems.

🔁 Clean Architecture View
User
  ↓
Agent (control loop)
  ↓
LLM (decision engine)
  ↓
Agent executes tools
  ↓
External APIs / tools
  ↓
Agent feeds results back to LLM

while not done:
    response = llm(messages, tools)

    if response has tool_call:
        result = run_tool()
        append tool result to messages
    else:
        done = True
        return final answer

👉 Agent ≠ one LLM call
👉 It’s a control loop


5️⃣ Why Function Calling Is Critical

Without function calling:
	•	LLM generates text pretending to act

With function calling:
	•	LLM selects structured actions
	•	Your code executes safely

This separates:

AI as language model vs AI as decision engine


Goal: Build an agent that can ___

Tools needed:
1. Tool A
2. Tool B

Agent Loop:
- Send user message to LLM
- If tool call → execute tool
- Append result
- Repeat until final answer

Edge Cases:
- Invalid tool arguments
- Tool failure
- Infinite loops

"""

def call_llm(messages, tools):
    print("\nLLM sees messages:", messages)

    # If tool result already exists, return final answer
    for msg in messages:
        if msg["role"] == "tool":
            return {
                "type": "final",
                "content": f"The answer is {msg['content']}"
            }

    # Otherwise request tool
    return {
        "type": "tool_call",
        "tool_name": "calculator",
        "arguments": {"expression": "2 + 2"}
    }

def calculator(expression: str) -> str:
    """Example tool the agent can use"""
    return str(eval(expression))


def run_agent(user_input):
    messages = [{"role": "user", "content": user_input}]
    tools = ["calculator"]

    while True:
        response = call_llm(messages, tools)

        if response["type"] == "tool_call":
            tool_name = response["tool_name"]
            args = response["arguments"]

            if tool_name == "calculator":
                result = calculator(args["expression"])

            print("Tool result:", result)

            messages.append({
                "role": "tool",
                "name": tool_name,
                "content": result
            })

        else:
            return response["content"]

