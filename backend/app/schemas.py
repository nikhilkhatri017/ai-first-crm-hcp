from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class InteractionState(BaseModel):
    hcpName: Optional[str] = None
    interactionType: Optional[str] = "Meeting"
    date: Optional[str] = None
    time: Optional[str] = None
    attendees: List[str] = Field(default_factory=list)
    topicsDiscussed: Optional[str] = None
    materialsShared: List[str] = Field(default_factory=list)
    samplesDistributed: List[str] = Field(default_factory=list)
    sentiment: Optional[str] = "Neutral"
    outcomes: Optional[str] = None
    followUpActions: Optional[str] = None
    suggestedFollowups: List[str] = Field(default_factory=list)
    complianceStatus: Optional[str] = None
    complianceWarnings: List[str] = Field(default_factory=list)
    summary: Optional[str] = None
    rawNotes: Optional[str] = None


class ChatRequest(BaseModel):
    message: str
    currentInteraction: InteractionState


class ChatResponse(BaseModel):
    assistantMessage: str
    action: str
    interactionPatch: Dict[str, Any]
    updatedInteraction: InteractionState


class SaveInteractionRequest(BaseModel):
    interaction: InteractionState


class SaveInteractionResponse(BaseModel):
    id: int
    message: str