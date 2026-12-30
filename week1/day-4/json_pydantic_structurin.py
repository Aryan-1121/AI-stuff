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

class UserTicket(BaseModel):
    name: str
    product: str
    issue: str
    contact_email: str
    contact_phone: str

schema = UserTicket.model_json_schema()

response_format = {
    "type" : "json_object"
}

user_complaint_text = "Hi, my name is Aryan, I bought a Badminton from your website 2 weeks ago and it arrived broken. I want a refund or replacement. you can contact me at aryan@example.com or 9988776655"
system_prompt = "You are a customer support assistant. You will receive a user complaint {user_complaint_text} and you need to extract the following information from it: name, product, issue, contact_email, contact_phone. Please provide the output in valid JSON format in this schema format {schema}"


message_system = {
    "role": "system",
    "content": system_prompt
}

message_user = {
    "role": "user",
    "content": user_complaint_text
}

messages = [message_system, message_user]
# response = client.chat.completions.create(model=model, messages=messages, max_tokens=500)

#  this is the response from LLM - 
# response: ```json
# {
#   "name": "Aryan",
#   "product": "Badminton",
#   "issue": "Arrived broken; requests refund or replacement",
#   "contact_email": "aryan@example.com",
#   "contact_phone": "9988776655"
# }

#  important note : we need to update the response format to give response in valid JSON format without any extra words or characters. So we can use Pydantic to define a model for the extracted information and then parse the response into that model.
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

response = response.choices[0].message.content
print(response)


# abhi isko json library ki help se parse kar k print kar lenge . jo ki either hum downstream S/W ya App ko pass karenge ya json ko hi directly send kar denge ya kisi object me convert kar k bheja jaa skta hai 

import json

raw_json = response
parsed_json = json.loads(raw_json)
print(parsed_json)

# now conver this to the class UserTicket to print the values of the attributes of the class UserTicket
user_ticket = UserTicket(**parsed_json)
print(user_ticket)

print(user_ticket.product)
print(user_ticket.issue)
print(user_ticket.contact_email)
print(user_ticket.contact_phone)

