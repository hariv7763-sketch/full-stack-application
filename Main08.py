from fastapi import FastAPI
from routes import router
myapp = FastAPI()
myapp.include_router(router)