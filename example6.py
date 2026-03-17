import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(api_key = os.getenv("OPEN_API_KEY"))

database = {
    'Nome_Usuario': ['Gabriel', 'Igor', 'Antony'],
    'Estrelas': [5,1,3], 
    'Conteudo' : ["Lugar Maravilhoso, irei voltar", "Odiei, Levei uma facada e a comida me fez mal"
        , "Fui assediado, odiei"], 
    'Local_Avaliado': ["San Picui","San Picui","San Picui"]
}
db = pd.DataFrame(database)
def analisar_db(row):
    
    prompt = f"""
        Analise esta review da seguinte forma :
        - caso houver(-0.20) : enganação, agressão verbal, roubo, má higiene, 2 estrelas.
        - caso houver( -0.25) : assedio sexual, 1 estrela, comida ruim.
        - caso houver( -1 ) : Violencia, racismo.
        Review: <review>
            Usuário: {row['Nome_Usuario']},
            Estrelas : {row['Estrelas']},
            Conteudo : {row['Conteudo']},
            Local : {row['Local_Avaliado']}
        </review>
        Agora calcule a pontuação das review, retorne uma de cada vez
        """

    response = client.chat.completions.create(
        model = "gpt-4",
        messages=[
            {
                "role" : "system",
                "content" : "Você é um analista de dados e segurança de locais turisticos"
                },
            {
                "role" : "user",
                "content" : prompt
            }
        ]
    )
    return response.choices[0].message.content
    
db['Nivel_risco']  = db.apply(analisar_db, axis=1)
print(db)
db.to_csv("reviews_analisadas", index=False)