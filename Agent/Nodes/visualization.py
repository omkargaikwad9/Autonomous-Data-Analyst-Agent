import os
import pandas as pd
import matplotlib.pyplot as plt

from Agent.state import AgentState

from datetime import datetime


OUTPUT_DIR = "data/generated"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def visualization_node(state:AgentState) -> AgentState:
    if not state.get("results"):
        state["chart_path"] = "No sufficient data available to generate visualization."
        return state
    

    df = pd.DataFrame(state["results"])

    if df.shape[1] < 2:
        state["chart_path"] = None
        return state
    
    x_col = df.columns[0]
    y_col = df.columns[1]

    plt.figure()
    df.plot(kind="bar",x = x_col , y = y_col, legend= False)
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.title(state["question"])


    filename = f"chart_{datetime.utcnow().timestamp()}.png"

    path = os.path.join(OUTPUT_DIR,filename)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


    state["chart_path"] = path

    return state

