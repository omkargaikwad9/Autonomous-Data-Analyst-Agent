from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="Autonomous Data Analyst Agent"
)

app.include_router(router)
