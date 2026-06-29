import os
from secret_key import langchain_openaikey
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_core.runnables import RunnableSequence

os.environ['OPENAI_API_KEY'] = langchain_openaikey
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)

def generate_restaurant_name_and_items(cuisine):
    cuisine_name = PromptTemplate(
    input_variables=["cuisine"],
    template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for this.")
    chain_name = RunnableSequence(first=cuisine_name, last=llm)
    
    cuisine_items = PromptTemplate(
    input_variables=["cuisine"],
    template="Suggest 5 menu items for {cuisine} with numbering")
    chain_menu = RunnableSequence(first=cuisine_items, last=llm)

    combined = RunnableParallel({ "name": chain_name,"menu": chain_menu })
    
    result = combined.invoke({"cuisine":cuisine})
    return result

if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Indian"))
