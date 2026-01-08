from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers.articles import router

app = FastAPI(title="Python Backend Assessment")
# app/main.py
@app.get("/")
def root():
    return {"message": "FastAPI backend is running 🚀"}

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(router)
