from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain-course!")

prompt_template = """
Given the topic {topic}, I want you to create:
1. A short summary
2. Two interesting facts about it
"""

prompt = PromptTemplate(input_variables=["topic"], template=prompt_template)
llm = ChatOpenAI(model="gpt-6.2-sol")
#llm = ChatOllama(temperature = 0, model = "gemma3:270m")
chain = prompt | llm

response = chain.invoke({"topic": "cricket"})

print(response.content)





if __name__ == "__main__":
    main()
