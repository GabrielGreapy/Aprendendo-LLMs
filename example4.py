import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(api_key = os.getenv("OPEN_API_KEY"))
review_estrela = int(input("Quantas estrelas?"))
review_conteudo =  input("Coloque uma review aqui: ")
review = str(review_estrela) + review_conteudo

response = client.responses.create(
    model = "gpt-4",
    input="Defina se a seguinte review tem um ambiente criminoso.Comece com 0, Adicione 0.250 a cada seguinte transgressão: Má-higiene, Enganação, Comida de má qualidade. Caso tenha assedio sexual ou violencia adicione 1.0: " + review)
print(response.output_text)