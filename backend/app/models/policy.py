from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class PolicyBase(BaseModel):
    title: str = Field(..., example="농업 재정 지원 정책")
    description: Optional[str] = Field(None, example="농가에 대한 재정 지원 정책")
    effective_date: datetime = Field(..., example="2024-01-01T00:00:00Z")
    end_date: Optional[datetime] = Field(None, example="2025-12-31T23:59:59Z")
    budget: float = Field(..., example=5000000.0)
    sector: str = Field(..., example="농업")

class PolicyCreate(PolicyBase):
    pass

class PolicyUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    effective_date: Optional[datetime]
    end_date: Optional[datetime]
    budget: Optional[float]
    sector: Optional[str]

class Policy(PolicyBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

# Data model for simulation input
class SimulationInput(BaseModel):
    policy_id: int
    scenario: dict = Field(..., example={"budget_increase": 0.1, "land_use_change": 0.05})

# Simulation result
class SimulationResult(BaseModel):
    policy_id: int
    scenario: dict
    predicted_effect: float
    confidence_interval: List[float]
