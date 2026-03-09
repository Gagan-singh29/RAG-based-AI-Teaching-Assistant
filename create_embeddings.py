import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

JSON_DIR = "jsons"
jsons = [f for f in os.listdir(JSON_DIR) if f.endswith(".json")]  # List all the jsons 
my_dicts = []
chunk_id = 0
JSON_DIR = "jsons"

for json_file in jsons:
    try:
        file_path = os.path.join(JSON_DIR, json_file)

        with open(file_path, "rb") as f:
            raw = f.read()

        text = raw.decode("utf-8", errors="ignore")
        content = json.loads(text)

    except Exception as e:
        print(f" Skipping {json_file}: {e}")
        continue

    print(f"Creating Embeddings for {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])
       
    for i, chunk in enumerate(content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk) 
# print(my_dicts)

df = pd.DataFrame.from_records(my_dicts)
# Save this dataframe
joblib.dump(df, 'embeddings.joblib')

