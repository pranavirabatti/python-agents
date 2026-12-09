
import ollama
import json

# 1. Our Python tool
def calculator(expression):
    allowed = set("0123456789+-*/(). ")
    
    if not expression or not set(expression) <= allowed:
        return "Invalid mathematical expression"

    try:
        return eval(expression, {"__builtins__": {}}, {})
    except Exception:
        return "Calculation error"


# 2. Describe the tool to the AI
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Use this tool to perform mathematical calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression, e.g. 250 * 40"
                    }
                },
                "required": ["expression"]
            }
        }
    }
]


# 3. Ask the user
question = input("You: ")

# 4. Send question and available tools to the model
response = ollama.chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant. Use the calculator tool for mathematical calculations."
        },
        {
            "role": "user",
            "content": question
        }
    ],
    tools=tools
)

# 5. Check whether the AI requested a tool
message = response["message"]

if message.get("tool_calls"):

    for tool_call in message["tool_calls"]:

        function_name = tool_call["function"]["name"]
        arguments = tool_call["function"]["arguments"]

        print("\nAgent decided to use:", function_name)
        print("Tool arguments:", arguments)

        # 6. Execute the Python tool
        if function_name == "calculator":
            result = calculator(arguments["expression"])

            print("Calculator result:", result)

            # 7. Send tool result back to the AI
            final_response = ollama.chat(
                model="qwen3:0.6b",
                messages=[
                    {"role": "system", "content": "Explain the result clearly."},
                    {"role": "user", "content": question},
                    message,
                    {
                        "role": "tool",
                        "tool_name": "calculator",
                        "content": str(result)
                    }
                ]
            )

            print("\nAgent:", final_response["message"]["content"])

else:
    print("\nAgent:", message["content"])
