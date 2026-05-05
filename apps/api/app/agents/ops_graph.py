"""LangGraph stub for the Ops Agent — replace nodes with real LLM + tools."""

from typing import TypedDict

from langgraph.graph import END, StateGraph


class OpsState(TypedDict, total=False):
    brief: str
    plan_summary: str


async def parse_brief(state: OpsState) -> OpsState:
    return {**state, "plan_summary": f"(stub) Parsed brief: {state.get('brief', '')[:200]}..."}


def build_ops_graph():
    g = StateGraph(OpsState)
    g.add_node("parse_brief", parse_brief)
    g.set_entry_point("parse_brief")
    g.add_edge("parse_brief", END)
    return g.compile()


ops_app = build_ops_graph()
