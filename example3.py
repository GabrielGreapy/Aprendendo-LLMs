import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(api_key = os.getenv("OPEN_API_KEY"))

review = input("Coloque uma review aqui: ")

response = client.responses.create(
    model = "gpt-5.4",
    input="Defina se a seguinte review tem um ambiente criminoso: Se tiver responda 'SIM' e se não tiver 'NÃO': " + review
)
print(response.output_text)