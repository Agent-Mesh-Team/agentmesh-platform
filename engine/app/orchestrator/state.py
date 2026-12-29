from typing import Annotated, NotRequired, TypedDict


def append(current: list[str], update: list[str]) -> list[str]:
    return current + update


class WorkflowState(TypedDict):
    topic: str
    messages: Annotated[list[str], append]
    approval_required: NotRequired[bool]
    approved: NotRequired[bool]
