from fastapi import APIRouter, Depends

from backend.auth.dependencies import get_current_user
from backend.database.history_service import (
    get_history,
    delete_history
)

router = APIRouter(
    prefix="/history",
    tags=["Investigation History"]
)


@router.get("")
def history(user: dict = Depends(get_current_user)):

    records = get_history(user["id"])

    return {
        "total": len(records),
        "history": records
    }


@router.delete("")
def clear_history(user: dict = Depends(get_current_user)):

    deleted = delete_history(user["id"])

    return {
        "message": "History deleted successfully",
        "deleted_records": deleted
    }
