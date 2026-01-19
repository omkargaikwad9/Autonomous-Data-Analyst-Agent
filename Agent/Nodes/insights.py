import os
import pandas as pd
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from Agent.prompts.sql_prompts import insights_prompt as INSIGHTS_PROMPT


from Agent.state import AgentState

llm = ChatGroq(
    api_key=os.getenv("groq_api_key"),
    model="llama-3.1-8b-instant",
    temperature=0)



def insights_node(state:AgentState) -> AgentState:
    if not state.get("results"):
        state["insights"] = "No sufficient data available to generate insights."
        return state
    
    df = pd.DataFrame(state["results"])


    #Basic state (grounding)
    summary = df.describe(include="all").to_dict()

    prompt = PromptTemplate(
        input_variables = ["question","data"],
        template= INSIGHTS_PROMPT
    )

    chain = prompt | llm

    response = chain.invoke({
        "question":state["question"],
        "data":state["results"]
    })

    state["insights"] = response.content.strip()

    return state


