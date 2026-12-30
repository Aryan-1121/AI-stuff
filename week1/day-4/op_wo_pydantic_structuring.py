import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"


user_complaint_text = "Hi, my name is Aryan, I bought a Badminton from your website 2 weeks ago and it arrived broken. I want a refund or replacement. you can contact me at aryan@example.com or 9988776655"

# system_prompt = "You are a customer support assistant. You will receive a user complaint and you need to extract the following information from it: name, product, issue, contact_email, contact_phone."
system_prompt = "You are a customer support assistant. You will receive a user complaint and you need to extract the following information from it: name, product, issue, contact_email, contact_phone. Please provide the output in valid JSON format without any extra words or characters."


message_system = {
    "role": "system",
    "content": system_prompt
}

message_user = {
    "role": "user",
    "content": user_complaint_text
}

messages = [message_system, message_user]
# response = client.chat.completions.create(model=model, messages=messages)
response = client.chat.completions.create(model=model, messages=messages, max_tokens=500)

#  this is the response from LLM - 

# response: **Extracted Information**
# - **Name:** Aryan  
# - **Product:** Badminton  
# - **Issue:** Arrived broken  
# - **Contact Email:** aryan@example.com  
# - **Contact Phone:** 9988776655


# this certainly is not good format for extracting structured data. We can use Pydantic to define a model for the extracted information and then parse the response into that model.



# even if I updated the system prompt to give JSON o/p  it gives me a response like this -

# response: ```json
# {
#   "name": "Aryan",
#   "product": "Badminton",
#   "issue": "The item arrived broken and I am requesting a refund or replacement.",
#   "contact_email": "aryan@example.com",
#   "contact_phone": "9988776655"
# }

# this is somewhat better, but still not exactly a valid json with some extra words and characters. So we can use Pydantic to parse the response and extract the structured data. even if it gives valid json we should use Pydantic to validate the data and ensure that it is in the correct format. can't trust the LLM to always give valid json. So we can use Pydantic to parse the response and extract the structured data.

print(f"response: {response.choices[0].message.content}")




