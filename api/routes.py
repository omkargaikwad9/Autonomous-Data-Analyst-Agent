from fastapi import APIRouter, HTTPException

from pydantic import BaseModel
from Agent.graph import build_agent

router = APIRouter()
agent_graph = build_agent()

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    sql: str
    results: list[dict] | None
    insights: str
    chart_path: str | None
    schema : dict | None



@router.post("/analyze",response_model=QueryResponse)
def analyze(request:QueryRequest):

    try:
        result = agent_graph.invoke(
            {
                "question":request.question,
                "retries":0
            }
        )

        return {
            "sql": result.get("sql"),
            "results": result.get("results"),
            "insights": result.get("insights"),
            "chart_path": result.get("chart_path"),
            "schema": result.get("schema")
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    