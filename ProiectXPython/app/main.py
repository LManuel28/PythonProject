from fastapi import FastAPI
import app.routes.math_routes as math_routes
from app.database import init_db

app = FastAPI(title="Async Math Service")

@app.on_event("startup")
async def startup_event():
    await init_db()

app.include_router(math_routes.router)
