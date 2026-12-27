import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client = Groq(api_key=my_api_key)
# model = "llama-3.3-70b-versatile"
# model = "llama-3.1-8b-instant"
# not able to find above models, so using the below model for now from groq official website
model = "openai/gpt-oss-20b"

role = "user"
prompt = "Who is Mr. Beast?" 
message = {
    "role": role, 
    "content": prompt
    }

messages = [message]
response = client.chat.completions.create(
    model=model,
    messages=messages
)

print("\n\n\n")
print("Response from the model in JSON format:")
print(response.json())

print("\n\n\n")
print(response.choices[0].message.content)

