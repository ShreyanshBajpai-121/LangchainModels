from langchain_huggingface import HuggingFaceEmbeddings


import os
os.environ['HF_HOME']='d:/huggingface_cache'

embedding=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text="who is the current prime minister of india"
vector=embedding.embed_query(text)

print(str(vector))