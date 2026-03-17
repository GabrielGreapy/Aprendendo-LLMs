import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(api_key = os.getenv("OPEN_API_KEY"))
review_estrela = int(input("Quantas estrelas?"))
review_conteudo =  input("Coloque uma review aqui: ")
review = str(str(review_estrela) + "Estrelas: ") + review_conteudo 

response = client.responses.create(
    model = "gpt-4",
    input="Defina se a seguinte review tem um ambiente criminoso.Comece com 0, Adicione 0.250 a cada seguinte transgressão: Má-higiene, Enganação, Comida de má qualidade. Caso tenha assedio sexual ou violencia adicione 1.0. Se tiver 1 estrela adicione 1, se tiver 2 adicione 0.250, 4 e 5 estrelas diminua 0.250: Me mostre apenas o numero resultante " + review)
print(response.output_text)