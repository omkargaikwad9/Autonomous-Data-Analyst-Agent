from typing import Dict, Any, Optional, TypedDict , List

class AgentState(TypedDict):

    question:str
    schema:Dict[str,Any]
    sql:str
    results:List[Dict[str,Any]]
    retries: int
    error: str | None
    is_valid: bool
    insights: str
    chart_path: Optional[str]