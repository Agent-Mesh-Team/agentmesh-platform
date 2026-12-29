from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/agents", tags=["agents"])
_agents: dict[str, dict] = {}


class Agent(BaseModel):
    name: str
    role: str = "worker"


@router.get("")
async def list_agents():
    return list(_agents.values())


@router.post("")
async def create_agent(agent: Agent):
    item = {"id": str(__import__("uuid").uuid4()), **agent.model_dump()}
    _agents[item["id"]] = item
    return item


@router.get("/{agent_id}")
async def get_agent(agent_id: str):
    if agent_id not in _agents:
        raise HTTPException(404, "Agent not found")
    return _agents[agent_id]


@router.delete("/{agent_id}", status_code=204)
async def delete_agent(agent_id: str):
    if agent_id not in _agents:
        raise HTTPException(404, "Agent not found")
    del _agents[agent_id]
