import os

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams


def ingest_texts(texts: list[str], *, agent_id: str, workspace_id: str, collection: str = "agentmesh") -> int:
    client = QdrantClient(url=os.getenv("QDRANT_URL", "http://localhost:6333"))
    if not client.collection_exists(collection):
        client.create_collection(collection, vectors_config=VectorParams(size=384, distance=Distance.COSINE))
    # Replace with a local embedding call (for example sentence-transformers) in production ingestion.
    points = [
        PointStruct(id=index + 1, vector=[0.0] * 384, payload={"text": text, "agent_id": agent_id, "workspace_id": workspace_id})
        for index, text in enumerate(texts)
    ]
    client.upsert(collection_name=collection, points=points)
    return len(points)
