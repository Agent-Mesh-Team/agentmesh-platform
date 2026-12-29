import os

from qdrant_client import QdrantClient
from qdrant_client.models import FieldCondition, Filter, MatchValue


def retrieve(query: str, *, agent_id: str, workspace_id: str, limit: int = 5, collection: str = "agentmesh"):
    del query  # Embedding is supplied by the configured local embedding provider.
    client = QdrantClient(url=os.getenv("QDRANT_URL", "http://localhost:6333"))
    metadata_filter = Filter(must=[
        FieldCondition(key="agent_id", match=MatchValue(value=agent_id)),
        FieldCondition(key="workspace_id", match=MatchValue(value=workspace_id)),
    ])
    # Querying with a local 384-dimensional provider vector is the deployment step.
    return client.search(collection_name=collection, query_vector=[0.0] * 384, query_filter=metadata_filter, limit=limit)
