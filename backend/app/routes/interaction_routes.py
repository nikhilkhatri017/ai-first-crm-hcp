from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.agent.graph import crm_agent_graph
from app.database import get_db
from app.models import Interaction
from app.schemas import (
    ChatRequest,
    ChatResponse,
    InteractionState,
    SaveInteractionRequest,
    SaveInteractionResponse,
)


router = APIRouter(prefix="/api/interactions", tags=["Interactions"])


def merge_interaction(
        current: InteractionState,
        patch: dict,
) -> InteractionState:
    current_dict = current.model_dump()

    for key, value in patch.items():
        if value is not None:
            current_dict[key] = value

    return InteractionState(**current_dict)


@router.post("/chat", response_model=ChatResponse)
def chat_with_agent(payload: ChatRequest):
    result = crm_agent_graph.invoke(
        {
            "message": payload.message,
            "current_interaction": payload.currentInteraction.model_dump(),
            "action": "",
            "patch": {},
            "assistant_message": "",
        }
    )

    patch = result.get("patch", {})
    updated_interaction = merge_interaction(payload.currentInteraction, patch)

    return ChatResponse(
        assistantMessage=result.get("assistant_message", "Done."),
        action=result.get("action", "unknown"),
        interactionPatch=patch,
        updatedInteraction=updated_interaction,
    )


@router.post("/save", response_model=SaveInteractionResponse)
def save_interaction(
        payload: SaveInteractionRequest,
        db: Session = Depends(get_db),
):
    interaction = payload.interaction

    db_interaction = Interaction(
        hcp_name=interaction.hcpName,
        interaction_type=interaction.interactionType,
        interaction_date=interaction.date,
        interaction_time=interaction.time,
        attendees=interaction.attendees,
        topics_discussed=interaction.topicsDiscussed,
        materials_shared=interaction.materialsShared,
        samples_distributed=interaction.samplesDistributed,
        sentiment=interaction.sentiment,
        outcomes=interaction.outcomes,
        follow_up_actions=interaction.followUpActions,
        suggested_followups=interaction.suggestedFollowups,
        compliance_status=interaction.complianceStatus,
        compliance_warnings=interaction.complianceWarnings,
        summary=interaction.summary,
        raw_notes=interaction.rawNotes,
    )

    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)

    return SaveInteractionResponse(
        id=db_interaction.id,
        message="Interaction saved successfully.",
    )