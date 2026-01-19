from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from Agent.state import AgentState
from Agent.prompts.sql_prompts import sql_prompt as SQL_GENERATOR_PROMPT
import os
import dotenv
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("groq_api_key"),
    model="llama-3.1-8b-instant",
    temperature=0)




#Node Funciton

def sql_generator_node(state:AgentState)->AgentState:
    
    prompt = PromptTemplate(
        input_variables = ["schema","question"],
        template= SQL_GENERATOR_PROMPT
    )

    #creating chain 

    chain = prompt | llm
    
    # converting question in SQL query and take the data here
    response = chain.invoke ({
        "schema":state["schema"],
        "question": state["question"]
    })

    state["sql"] = response.content.replace("```sql","").replace("```","").strip()

    return state