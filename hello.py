from ollama import chat

response = chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "You are a helpful bank assistant."},
        {"role": "user", "content": "Hello, who are you?"},
    ],
)
print(response.message.content)