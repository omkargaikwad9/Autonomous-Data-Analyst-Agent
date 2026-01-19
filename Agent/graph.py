from langgraph.graph import StateGraph,END

from Agent.state import AgentState
from Agent.Nodes.schema import schema_inspector_node
from Agent.Nodes.sql_generator import sql_generator_node
from Agent.Nodes.sql_executer import sql_executer_node
from Agent.Nodes.validator import validator_node
from Agent.Nodes.insights import insights_node
from Agent.Nodes.visualization import visualization_node


def build_agent():

    graph = StateGraph(AgentState)

    graph.add_node("schema",schema_inspector_node)
    graph.add_node("sql_gen",sql_generator_node)
    graph.add_node("sql_exe",sql_executer_node)
    graph.add_node("validate",validator_node)
    graph.add_node("insights",insights_node)
    graph.add_node("visualization",visualization_node)


    graph.set_entry_point("schema")

    graph.add_edge("schema","sql_gen")
    graph.add_edge("sql_gen","sql_exe")
    graph.add_edge("sql_exe","validate")


    def route_after_validation(state:AgentState):
        
        if state["is_valid"]:
            return "insights"
        return "sql_gen"
    
    graph.add_conditional_edges(
        "validate",
        route_after_validation,
        {
            "insights": "insights",
            "sql_gen" : "sql_gen"
        }
    )
    
    graph.add_edge("insights","visualization")
    graph.add_edge("visualization", END)


    return graph.compile()
