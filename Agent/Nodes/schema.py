from sqlalchemy import inspect
from db.base import engine
from Agent.state import AgentState

from typing import Dict


def inspect_schema() -> dict:

    inspector = inspect(engine)

    schema_info = {}

    for table_name in inspector.get_table_names():
        columns = []
        for col in inspector.get_columns(table_name):
            columns.append({
                "name":col["name"],
                "type":str(col["type"]),
                "nullable": col["nullable"]
            })

        foreign_keys = []

        for fk in inspector.get_foreign_keys(table_name):
            foreign_keys.append({
                "column": fk["constrained_columns"],
                "ref_table": fk["referred_table"],
                "ref_column": fk["referred_columns"]
            })


        schema_info[table_name] = {
            "columns":columns,
            "foreign_keys":foreign_keys
        }


    return schema_info



def schema_inspector_node(state:AgentState):
    schema = inspect_schema()


    state["schema"] = schema

    return state
