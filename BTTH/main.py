from core.database import create_all_models
from models import *
from fastapi import FastAPI
from exception import *
from routers import AuRouter, UserRouter, StuRouter
create_all_models()
app = FastAPI()

http_error(app)
validate_error(app)
global_error(app)

app.include_router(AuRouter)
app.include_router(UserRouter)
app.include_router(StuRouter)

@app.get("/")
def home():
    return {
        "message": "API đang chạy"
    }

