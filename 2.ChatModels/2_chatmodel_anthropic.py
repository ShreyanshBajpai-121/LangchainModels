from langchain_anthropic import ChatAnthropic 
from dotenv import load_dotenv

load_dotenv()

model=ChatAnthropic(model='cluade-3-5-somset-20241022')
# you can set temerature and maxm token that you want as a parameter
result=model.invoke('What is the capital of india')

print(result.content)