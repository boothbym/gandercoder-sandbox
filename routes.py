from fastapi import APIRouter

router = APIRouter()

@router.get("/hello")
async def hello():
    return {"message": "Hello from Gandercoder!"}

@router.get("/goodbye")
async def goodbye():
    return {"message": "Goodbye from Gandercoder!"}