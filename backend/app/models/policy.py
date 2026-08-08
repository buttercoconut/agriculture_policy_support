"""
Policy model for agriculture policy support system.
"""
from pydantic import BaseModel
from typing import List

class PolicyBase(BaseModel):
    title: str
    description: str
    category: str
    status: str

class PolicyCreate(PolicyBase):
    pass

class Policy(PolicyBase):
    id: int
    farmers: List[int] = []
    organizations: List[int] = []

    class Config:
        orm_mode = True
