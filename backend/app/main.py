from fastapi import FastAPI
from .routes import policy

app = FastAPI(title="Agriculture Policy Support API")

app.include_router(policy.router)
