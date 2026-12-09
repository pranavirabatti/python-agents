
import ollama

# Tool 1
def calculator(a, b):
    return a + b

# Tool 2
def weather(city):
    return f"The weather in {city} is sunny."

# Tool 3
def greeting(name):
    return f"Hello {name}! Have a great day."

# Tell AI about available tools
tools = [
    {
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
    },
    {
        "type": "function",
        "function": {
            "name": "weather",
            "description": "Get weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"}
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "greeting",
            "description": "Greet a person",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"}
                },
                "required": ["name"]
            }
        }
    }
]

# Ask the user
question = input("Ask something: ")

# Send question and tools to AI
response = ollama.chat(
    model="qwen3:0.6b",
    messages=[{"role": "user", "content": question}],
    tools=tools
)

# Available Python functions
available_tools = {
    "calculator": calculator,
    "weather": weather,
    "greeting": greeting
}

# Execute whichever tool AI requests
for call in response["message"].get("tool_calls", []):
    name = call["function"]["name"]
    args = call["function"]["arguments"]

    result = available_tools[name](**args)
    print("Tool result:", result)

if not response["message"].get("tool_calls"):
    print("AI:", response["message"]["content"])
