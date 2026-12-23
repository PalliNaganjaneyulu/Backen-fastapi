from fastapi import FastAPI
from src.utils.db import get_db, Base, engine
from src.task.router import task_router

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(task_router)


