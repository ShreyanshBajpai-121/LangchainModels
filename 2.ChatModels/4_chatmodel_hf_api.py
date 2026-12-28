from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline

pipe = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct",
    max_new_tokens=256,
    device=-1
)

llm = HuggingFacePipeline(pipeline=pipe)

output = llm.invoke("Who is Leo Messi?")

print(output)