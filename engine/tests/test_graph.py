import pytest

from app.orchestrator.graph import StateGraph, analysis, approval_gate, finance, report, research


def test_workflow_nodes():
    state = {"topic": "market", "messages": [], "approval_required": True, "approved": False}
    assert "Research" in research(state)["messages"][0]
    assert "Analysis" in analysis(state)["messages"][0]
    assert "waiting" in approval_gate(state)["messages"][0]
    assert "Finance" in finance(state)["messages"][0]
    assert "Report" in report(state)["messages"][0]


def test_graph_compiles_when_langgraph_is_installed():
    if StateGraph is None:
        pytest.skip("langgraph is not installed")
    from app.orchestrator.graph import build_graph

    assert build_graph() is not None
