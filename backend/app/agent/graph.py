import json
from typing import Any, Dict, Literal, TypedDict

from langgraph.graph import END, StateGraph

from app.agent.tools import (
    classify_intent,
    edit_interaction,
    log_interaction,
    suggest_followups,
    summarize_interaction,
    validate_compliance,
)


class AgentState(TypedDict):
    message: str
    current_interaction: Dict[str, Any]
    action: str
    patch: Dict[str, Any]
    assistant_message: str


def _is_effectively_empty_interaction(current_interaction: Dict[str, Any]) -> bool:
    # Ignore default UI values that are present before user logging
    ignored_defaults = {
        "interactionType": "Meeting",
        "sentiment": "Neutral",
    }

    for key, value in current_interaction.items():
        if key in ignored_defaults and value == ignored_defaults[key]:
            continue
        if value is None:
            continue
        if isinstance(value, str) and value.strip() == "":
            continue
        if isinstance(value, list) and len(value) == 0:
            continue
        return False
    return True


def detect_intent(state: AgentState) -> AgentState:
    message = state["message"]
    current_interaction = state.get("current_interaction", {})

    # Guard: if form is still empty and message looks like a full narrative note,
    # treat it as log_interaction even if it contains words like "follow up".
    if _is_effectively_empty_interaction(current_interaction) and len(message.split()) >= 12:
        state["action"] = "log_interaction"
        return state

    result = classify_intent.invoke({"message": message})
    state["action"] = result.get("action", "log_interaction")
    return state


def route_action(
        state: AgentState,
) -> Literal[
    "log_interaction_node",
    "edit_interaction_node",
    "suggest_followups_node",
    "summarize_interaction_node",
    "validate_compliance_node",
]:
    action = state["action"]

    if action == "edit_interaction":
        return "edit_interaction_node"
    if action == "suggest_followups":
        return "suggest_followups_node"
    if action == "summarize_interaction":
        return "summarize_interaction_node"
    if action == "validate_compliance":
        return "validate_compliance_node"

    return "log_interaction_node"


def log_interaction_node(state: AgentState) -> AgentState:
    result = log_interaction.invoke({"message": state["message"]})
    state["patch"] = result
    state["assistant_message"] = "I extracted the interaction details and updated the form."
    return state


def edit_interaction_node(state: AgentState) -> AgentState:
    result = edit_interaction.invoke({"message": state["message"]})
    state["patch"] = result
    state["assistant_message"] = "I updated only the corrected fields while keeping the rest unchanged."
    return state


def suggest_followups_node(state: AgentState) -> AgentState:
    interaction_json = json.dumps(state["current_interaction"])
    result = suggest_followups.invoke({"interaction_json": interaction_json})
    state["patch"] = result
    state["assistant_message"] = "I generated compliant follow-up suggestions."
    return state


def summarize_interaction_node(state: AgentState) -> AgentState:
    interaction_json = json.dumps(state["current_interaction"])
    result = summarize_interaction.invoke({"interaction_json": interaction_json})
    state["patch"] = result
    state["assistant_message"] = "I summarized the interaction into CRM-ready language."
    return state


def validate_compliance_node(state: AgentState) -> AgentState:
    result = validate_compliance.invoke({"message": state["message"]})
    state["patch"] = result
    state["assistant_message"] = "I reviewed the note for potential compliance risks."
    return state


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("detect_intent", detect_intent)
    graph.add_node("log_interaction_node", log_interaction_node)
    graph.add_node("edit_interaction_node", edit_interaction_node)
    graph.add_node("suggest_followups_node", suggest_followups_node)
    graph.add_node("summarize_interaction_node", summarize_interaction_node)
    graph.add_node("validate_compliance_node", validate_compliance_node)

    graph.set_entry_point("detect_intent")

    graph.add_conditional_edges(
        "detect_intent",
        route_action,
        {
            "log_interaction_node": "log_interaction_node",
            "edit_interaction_node": "edit_interaction_node",
            "suggest_followups_node": "suggest_followups_node",
            "summarize_interaction_node": "summarize_interaction_node",
            "validate_compliance_node": "validate_compliance_node",
        },
    )

    graph.add_edge("log_interaction_node", END)
    graph.add_edge("edit_interaction_node", END)
    graph.add_edge("suggest_followups_node", END)
    graph.add_edge("summarize_interaction_node", END)
    graph.add_edge("validate_compliance_node", END)

    return graph.compile()


crm_agent_graph = build_graph()