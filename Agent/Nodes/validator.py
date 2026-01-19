from Agent.state import AgentState

MAX_RETRIES = 5

def validator_node(state:AgentState) -> AgentState:
        
    state["is_valid"] = True

    #SQL execution error

    if state.get("error"):
        state["is_valid"] = False


    #Empty result check
    if not state.get("result"):
            state["is_valid"] = False

    if not state["is_valid"]:
        state["retries"] +=1


        if state['retries'] > MAX_RETRIES:
            state["is_valid"] = True
            state["error"] = "Max retries exceeded. Returning best effort."

    return state




    