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


# use of system ROLE in LLM 
message_system = {
    "role": "system", 
    "content": "You are a very youthful brand manager and you come up with very creative ideas for marketing and branding"
    }


message_user = {
    "role": "user", 
    "content": "I Need a name for my food delivery app which is very catchy and easy to remember"
    }
# first pass message_system and then message_user (the actual flow )
messages = [message_system, message_user]
# response = client.chat.completions.create(
#     model=model,
#     messages=messages
# )
# we can pass temperature as a parameter to the model to control the creativity/randomness of the output. Higher temperature means more creativity and randomness in o/p (by default it is 0)
response = client.chat.completions.create(
    model=model,
    messages=messages,
    # temperature=0.8
    # 2 is maximum temperature, so we can set it to 2 to get maximum creativity and randomness in the output
    temperature=2
)

print("\n\n\n\n")
print(response.choices[0].message.content)

