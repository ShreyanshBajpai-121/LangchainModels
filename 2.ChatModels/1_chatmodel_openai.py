from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4',temperature=2)# temperaure optional hai
#if value of temerature low answer more deterministic and predictable
result=model.invoke("what is the capital of india")

# print(result)#print content and some extra information
print(result.content)