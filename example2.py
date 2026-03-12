from openai import OpenAI


import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

test = input("Make your question: ")

response = client.responses.create(
    model="gpt-5.4",
    input=test
)

print(response.output_text)