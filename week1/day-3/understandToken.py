import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"

role = "user"
prompt1 = "Hii!"
prompt2 = "Hii"
prompt3 = "Explain time travel under 100 words."
prompt4 = "write a 1000 word essay on current job market in India."

prompts = [prompt1, prompt2, prompt3, prompt4]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }
    messages = [message]
    # response = client.chat.completions.create(model=model, messages=messages)
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=500)
    usage = response.usage
    print(f"Prompt: {prompt} --> prompt tokens: {usage.prompt_tokens}, completion tokens: {usage.completion_tokens}, total tokens: {usage.total_tokens}, Finish-reason: {response.choices[0].finish_reason}")




