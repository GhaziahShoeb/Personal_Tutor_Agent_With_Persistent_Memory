"""
Pydantic models and schemas for the AI Tutor Agent.
"""

from pydantic import BaseModel
from typing import Optional, List


class User(BaseModel):
    """User profile schema."""
    name: str
    age: int
    skills: Optional[List[str]] = None
    bio: str
