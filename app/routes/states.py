from fastapi import APIRouter
from app.services.jagriti import get_states
router = APIRouter()

@router.get("/states")
async def states_list():
    return await get_states()
