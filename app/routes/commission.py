from fastapi import APIRouter
from app.services.jagriti import get_commissions
router = APIRouter()

@router.get("/commissions/{state_id}")
async def commissions_list(state_id: int):
    return await get_commissions(state_id)
