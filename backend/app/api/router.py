from fastapi import APIRouter

api_router = APIRouter(prefix="/api")

@api_router.get("/ping")
def ping():
    return {"message": "pong"}
