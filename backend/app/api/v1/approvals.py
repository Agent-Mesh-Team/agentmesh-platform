from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/approvals", tags=["approvals"])
_approvals: dict[str, dict] = {}


class Approval(BaseModel):
    run_id: str
    status: str = "pending"


@router.get("")
async def list_approvals():
    return list(_approvals.values())


@router.post("")
async def create_approval(approval: Approval):
    item = {"id": str(__import__("uuid").uuid4()), **approval.model_dump()}
    _approvals[item["id"]] = item
    return item


@router.post("/{approval_id}/{decision}")
async def decide(approval_id: str, decision: str):
    if approval_id not in _approvals:
        raise HTTPException(404, "Approval not found")
    if decision not in {"approve", "reject"}:
        raise HTTPException(422, "Decision must be approve or reject")
    _approvals[approval_id]["status"] = decision
    return _approvals[approval_id]
