#step 1 user se prompt lenge
# step 2 us prompt ko llm ke paas bhengene
# step 3 llm s respons ko display krayenge
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt=PromptTemplate(
  template='generate 5 intersting point on {topic}',
  input_variables=['topic']
)
model=ChatOpenAI()

parser=StrOutputParser()
#chain
# PromptInput
#     |
#  PromptTemplate
#      |
#  model(chatopenai)
#        |
# StrOutputParser
#        |
#      o/p(string)
chain=prompt | model | parser

result=chain.invoke({'topic':'Cricket'})
print(result)