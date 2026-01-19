import pandas as pd
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from db.base import engine
from Agent.state import AgentState



def sql_executer_node(state:AgentState) -> AgentState:

    sql_query = state["sql"]

    if not sql_query:
        state["error"] = "No sql query found"
        return state
    
    state["error"] = None

    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql_query))
            df = pd.DataFrame(result.fetchall(),columns=result.keys())
        print(df)

        state["results"] = df.to_dict(orient="records")


    except SQLAlchemyError as e:
        state["error"] = str(e)
        state["results"] = []

    return state
    
