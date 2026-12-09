import ollama

# Our tool
def calculator(a, b):
    return a + b

# Ask the LLM
response = ollama.chat(
    model="qwen3:0.6b",
    messages=[
        {"role": "user", "content": "What is 20 + 30? Use a calculator."}
    ],
    tools=[{
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Add two numbers",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"}
                },
                "required": ["a", "b"]
            }
        }
    }]
)

# Execute the tool if requested
if response["message"].get("tool_calls"):
    args = response["message"]["tool_calls"][0]["function"]["arguments"]
    result = calculator(args["a"], args["b"])
    print("Agent answer:", result)
else:
    print(response["message"]["content"])
