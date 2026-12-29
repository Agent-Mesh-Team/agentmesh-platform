import asyncio

import redis.asyncio as redis
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.core.config import settings

router = APIRouter(tags=["executions"])


@router.websocket("/ws/executions/{run_id}")
async def execution_stream(websocket: WebSocket, run_id: str):
    await websocket.accept()
    client = redis.from_url(settings.redis_url)
    pubsub = client.pubsub()
    await pubsub.subscribe(f"executions:{run_id}")
    try:
        while True:
            message = await pubsub.get_message(ignore_subscribe_messages=True, timeout=1.0)
            if message:
                data = message["data"]
                await websocket.send_text(data.decode() if isinstance(data, bytes) else str(data))
            await asyncio.sleep(0.05)
    except WebSocketDisconnect:
        pass
    finally:
        await pubsub.unsubscribe(f"executions:{run_id}")
        await pubsub.close()
        await client.aclose()
