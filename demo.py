from langchain_ollama import ChatOllama
#Load mistal model
llm=ChatOllama(model="deepseek-r1")
s=input("Enter your message: ")
response=llm.invoke(s)
print(response)