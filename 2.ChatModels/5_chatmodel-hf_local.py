from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline

# download model in d drive ye 2 line hai
import os
os.environ['HF_HOME']='d:/huggingface_cache'

llm=HuggingFacePipeline.from_model_id(
  model_id='TinyLlama/TinyLlama-1.1B-chat-v1.0',
  task='text-generation',
  pipeline_kwargs=dict(
    temperature=0.5,
    max_new_tokens=100
  )
)
model=ChatHuggingFace(llm=llm)

result=model.invoke("who is the current prime Minister of India")

print(result.content)
