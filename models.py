"""
Pydantic models for the Commuter Assistance Agent.
Follows the exact format specified in the Agents Format Guide.
"""
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from enum import Enum


class Status(str, Enum):
    """Status enum for agent responses."""
    SUCCESS = "success"
    ERROR = "error"


class Role(str, Enum):
    """Message role enum."""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class Message(BaseModel):
    """Message model for agent requests."""
    role: Role
    content: str


class AgentRequest(BaseModel):
    """
    Standard request format for all agents.
    Must accept this exact structure.
    """
    messages: List[Message]


class AgentResponse(BaseModel):
    """
    Standard response format for all agents.
    Must return this exact structure.
    """
    agent_name: str
    status: Status
    data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str
    agent_name: str
    ready: bool
