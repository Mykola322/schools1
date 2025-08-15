import asyncio

from fastapi import FastAPI
import uvicorn
from app.db.models import create_db
from app.routes.users import users_route
from app.routes.subjects import subjects_route


app = FastAPI(root_path="/api")
app.include_router(users_route)
app.include_router(subjects_route)


if __name__ == "__main__":
#   asyncio.run(create_db())
    uvicorn.run("main:app", reload=True)

