from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="Open Food Facts Semantic Search"
)

app.include_router(router)
