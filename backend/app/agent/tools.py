import json
from datetime import datetime
from typing import Any, Dict

from groq import BadRequestError
from langchain_core.tools import tool
from langchain_groq import ChatGroq

from app.config import settings


llm = ChatGroq(
    api_key=settings.groq_api_key,
    model=settings.groq_model,
    temperature=0.1,
)

reasoning_llm = ChatGroq(
    api_key=settings.groq_api_key,
    model=settings.groq_reasoning_model,
    temperature=0.1,
)


def _invoke_with_fallback(primary_llm: ChatGroq, prompt: str, fallback_model: str) -> str:
    try:
        return primary_llm.invoke(prompt).content
    except BadRequestError as exc:
        message = str(exc)
        if "model_decommissioned" in message or "decommissioned" in message:
            fallback_llm = ChatGroq(
                api_key=settings.groq_api_key,
                model=fallback_model,
                temperature=0.1,
            )
            return fallback_llm.invoke(prompt).content
        raise


def _safe_json_parse(content: str) -> Dict[str, Any]:
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        start = content.find("{")
        end = content.rfind("}") + 1
        if start >= 0 and end > start:
            try:
                return json.loads(content[start:end])
            except json.JSONDecodeError:
                return {}
        return {}


@tool
def classify_intent(message: str) -> Dict[str, Any]:
    """
    Classify user intent for routing within LangGraph.
    """
    prompt = f"""
Classify the user message into exactly one action.

Allowed actions:
- log_interaction
- edit_interaction
- suggest_followups
- summarize_interaction
- validate_compliance

Rules:
- If user is correcting/changing existing fields -> edit_interaction
- If user asks for next steps/recommendations -> suggest_followups
- If user asks for summary/recap -> summarize_interaction
- If user asks compliance/risk/safe claim check -> validate_compliance
- Otherwise -> log_interaction

Return JSON only:
{{
  "action": "one_of_the_allowed_actions"
}}

Message:
{message}
"""
    content = _invoke_with_fallback(llm, prompt, "llama-3.1-8b-instant")
    parsed = _safe_json_parse(content)
    action = parsed.get("action", "log_interaction")
    if action not in {
        "log_interaction",
        "edit_interaction",
        "suggest_followups",
        "summarize_interaction",
        "validate_compliance",
    }:
        action = "log_interaction"
    return {"action": action}


@tool
def log_interaction(message: str) -> Dict[str, Any]:
    """
    Extract a new HCP interaction from natural language and return CRM fields.
    """
    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M")

    prompt = f"""
Extract HCP interaction information from the message.

Today is {today}.
Current time is {current_time}.

Return JSON only with these fields:
{{
  "hcpName": string or null,
  "interactionType": string or null,
  "date": string or null,
  "time": string or null,
  "attendees": array,
  "topicsDiscussed": string or null,
  "materialsShared": array,
  "samplesDistributed": array,
  "sentiment": "Positive" | "Neutral" | "Negative" | null,
  "outcomes": string or null,
  "followUpActions": string or null,
  "rawNotes": string
}}

Message:
{message}
"""
    content = _invoke_with_fallback(llm, prompt, "llama-3.1-8b-instant")
    parsed = _safe_json_parse(content)
    parsed["rawNotes"] = message
    return parsed


@tool
def edit_interaction(message: str) -> Dict[str, Any]:
    """
    Extract only fields that the user wants to modify in an existing interaction.
    """
    today = datetime.now().strftime("%Y-%m-%d")

    prompt = f"""
The user wants to edit an existing CRM interaction.

Today is {today}.

Extract ONLY the fields explicitly corrected or changed by the user.

Return JSON only. Include only changed fields from this list:
{{
  "hcpName": string,
  "interactionType": string,
  "date": string,
  "time": string,
  "attendees": array,
  "topicsDiscussed": string,
  "materialsShared": array,
  "samplesDistributed": array,
  "sentiment": "Positive" | "Neutral" | "Negative",
  "outcomes": string,
  "followUpActions": string
}}

Do not include unchanged fields.

Message:
{message}
"""
    content = _invoke_with_fallback(llm, prompt, "llama-3.1-8b-instant")
    return _safe_json_parse(content)


@tool
def suggest_followups(interaction_json: str) -> Dict[str, Any]:
    """
    Suggest sales-relevant follow-up actions based on the current interaction.
    """
    prompt = f"""
Based on this HCP interaction, suggest 3 compliant follow-up actions.

Return JSON only:
{{
  "suggestedFollowups": [
    "string",
    "string",
    "string"
  ]
}}

Interaction:
{interaction_json}
"""
    content = _invoke_with_fallback(reasoning_llm, prompt, "llama-3.3-70b-versatile")
    return _safe_json_parse(content)


@tool
def summarize_interaction(interaction_json: str) -> Dict[str, Any]:
    """
    Summarize the HCP interaction into a concise CRM-ready summary.
    """
    prompt = f"""
Summarize this HCP interaction in 1-2 concise CRM-ready sentences.

Return JSON only:
{{
  "summary": "string"
}}

Interaction:
{interaction_json}
"""
    content = _invoke_with_fallback(llm, prompt, "llama-3.1-8b-instant")
    parsed = _safe_json_parse(content)

    if isinstance(parsed, dict):
        summary = parsed.get("summary")
        if isinstance(summary, str) and summary.strip():
            return {"summary": summary.strip()}

    # fallback pass if JSON is malformed or missing summary key
    fallback_prompt = f"""
Write a concise 1-2 sentence CRM-ready summary for this HCP interaction.
Return plain text only (no JSON, no markdown, no bullets).

Interaction:
{interaction_json}
"""
    plain = _invoke_with_fallback(llm, fallback_prompt, "llama-3.1-8b-instant")
    plain = plain.replace("```", "").strip()

    return {"summary": plain} if plain else {}


@tool
def validate_compliance(message: str) -> Dict[str, Any]:
    """
    Check interaction notes for risky pharmaceutical sales compliance language.
    """
    prompt = f"""
Review the following HCP interaction note for pharmaceutical sales compliance risks.

Look for:
- unsupported superiority claims
- guaranteed efficacy
- off-label promotion
- inducements
- inappropriate patient-specific promises
- unsafe language

Return JSON only:
{{
  "complianceStatus": "Compliant" | "Needs Review",
  "complianceWarnings": [
    "string"
  ]
}}

Message:
{message}
"""
    content = _invoke_with_fallback(reasoning_llm, prompt, "llama-3.3-70b-versatile")
    return _safe_json_parse(content)