from langchain_openai import OpenAI
from dotenv import load_dotenv
#load the key of openai
load_dotenv()
 
#llm is a object
llm=OpenAI(model='gpt-3.5-turbo-instruct')
result=llm.invoke("what is the capital of India")

print(result)
