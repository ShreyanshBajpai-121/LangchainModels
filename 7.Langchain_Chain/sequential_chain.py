from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

prompt1=PromptTemplate(
  template='generate a detailed report on{topic}',
  input_variables=['topic']
)

prompt2=PromptTemplate(
  template='Generate a 5 pointer summary from the following text\n{text}',
  input_variables=['text']
)
model=ChatOpenAI()

parser=StrOutputParser()

chain=prompt1|model|parser|prompt2|model|parser
result=chain.invoke({'topic':'Unemployement in India'})
print(result)

# prompt1 model ke paas streing mai summary milegi vo same summary prompt 2 ke pas prompt 2 gya again model ke paas and us summary se 5 ponit string mai parser return kar dega