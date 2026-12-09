
import ollama

response = ollama.generate(
    model="qwen3:0.6b",
    prompt="What is 10 divided by 2? Explain in one sentence.",
    think=False,
    options={
        "temperature": 0.1,
        "num_predict": 150
    }
)

print("FULL RESPONSE:", response)
print("GENERATED TEXT:", repr(response["response"]))
