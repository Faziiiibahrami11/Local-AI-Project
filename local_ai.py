import ollama

MODEL_NAME = "qwen2.5:1.5b"

def local_ai(user_input):

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful local AI assistant. Answer briefly and clearly."
            },
            {
                "role": "user",
                "content": user_input
            }
        ],
        options={
            "num_ctx": 512,
            "num_predict": 150,
            "temperature": 0.5
        }
    )

    return response["message"]["content"]


print("Local AI Assistant")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("AI: Goodbye!")
        break

    answer = local_ai(question)
    print("\nAI:", answer)

import ollama

MODEL_NAME = "qwen2.5:1.5b"


def local_ai(user_input):
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful local AI assistant. "
                    "Answer briefly and clearly."
                )
            },
            {
                "role": "user",
                "content": user_input
            }
        ],
        options={
            "num_ctx": 512,
            "num_predict": 150,
            "temperature": 0.5
        }
    )

    return response["message"]["content"]


print("Local AI Assistant")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("AI: Goodbye!")
        break

    answer = local_ai(question)
    print("\nAI:", answer)
