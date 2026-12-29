"""Minimal LangGraph workflow: Research -> Analysis -> Finance -> Report."""

from typing import Any

try:
    from langgraph.graph import END, StateGraph
except ImportError:  # Keep imports usable in environments that only install core tests.
    END = "__end__"
    StateGraph = None

from app.orchestrator.state import WorkflowState


def research(state: WorkflowState) -> dict[str, Any]:
    return {"messages": [f"Research: gather sources for {state['topic']}"]}


def analysis(state: WorkflowState) -> dict[str, Any]:
    return {"messages": ["Analysis: synthesize findings"]}


def approval_gate(state: WorkflowState) -> dict[str, Any]:
    # LangGraph interrupt support can be added by calling interrupt(...) in a deployed graph.
    # This local skeleton keeps the gate explicit and configurable.
    if state.get("approval_required") and not state.get("approved"):
        return {"messages": ["Approval: waiting for human approval"]}
    return {"messages": ["Approval: granted"]}


def finance(state: WorkflowState) -> dict[str, Any]:
    return {"messages": ["Finance: estimate costs and risks"]}


def report(state: WorkflowState) -> dict[str, Any]:
    return {"messages": ["Report: publish workflow summary"]}


def build_graph():
    if StateGraph is None:
        raise RuntimeError("langgraph is not installed")
    graph = StateGraph(WorkflowState)
    graph.add_node("research", research)
    graph.add_node("analysis", analysis)
    graph.add_node("approval", approval_gate)
    graph.add_node("finance", finance)
    graph.add_node("report", report)
    graph.set_entry_point("research")
    graph.add_edge("research", "analysis")
    graph.add_edge("analysis", "approval")
    graph.add_edge("approval", "finance")
    graph.add_edge("finance", "report")
    graph.add_edge("report", END)
    return graph.compile()
