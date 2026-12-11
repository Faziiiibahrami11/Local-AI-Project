
import ollama
import os

# Load all training files
knowledge = ""

folder = "training_data"

for filename in os.listdir(folder):
    if filename.endswith(".txt"):
        path = os.path.join(folder, filename)

        with open(path, "r", encoding="utf-8") as file:
            knowledge += file.read() + "\n\n"

print("All training data loaded successfully!")

# Send knowledge to Qwen
response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a programming assistant. "
                "Use the following knowledge to answer questions:\n\n"
                + knowledge
            )
        },
        {
            "role": "user",
           "content": "According to the training data, what is the difference between supervised and unsupervised learning?"
        }
    ]
)

print("\nQwen Response:")
print(response["message"]["content"])
