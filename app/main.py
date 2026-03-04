from fastapi import FastAPI
from app.api import routers
from app.db.database import create_db_and_table


app = FastAPI(
    title= "url-shortening-device",
    version= "v1.0.0"
)


@app.on_event("startup")
def on_startup():
    create_db_and_table()


app.include_router(routers.api_router)