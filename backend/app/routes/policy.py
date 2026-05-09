from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..models.policy import PolicyCreate, Policy, PolicyUpdate
from ..dependencies.db_dependency import get_db
from ..models.policy_db import PolicyDB

router = APIRouter(prefix="/policies", tags=["policies"])

@router.post("/", response_model=Policy, status_code=status.HTTP_201_CREATED)
def create_policy(policy_in: PolicyCreate, db: Session = Depends(get_db)):
    policy = PolicyDB(**policy_in.dict())
    db.add(policy)
    db.commit()
    db.refresh(policy)
    return policy

@router.get("/", response_model=List[Policy])
def read_policies(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    policies = db.query(PolicyDB).offset(skip).limit(limit).all()
    return policies

@router.get("/{policy_id}", response_model=Policy)
def read_policy(policy_id: int, db: Session = Depends(get_db)):
    policy = db.query(PolicyDB).filter(PolicyDB.id == policy_id).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy

@router.put("/{policy_id}", response_model=Policy)
def update_policy(policy_id: int, policy_in: PolicyUpdate, db: Session = Depends(get_db)):
    policy = db.query(PolicyDB).filter(PolicyDB.id == policy_id).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    for var, value in vars(policy_in).items():
        if value is not None:
            setattr(policy, var, value)
    db.commit()
    db.refresh(policy)
    return policy

@router.delete("/{policy_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_policy(policy_id: int, db: Session = Depends(get_db)):
    policy = db.query(PolicyDB).filter(PolicyDB.id == policy_id).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    db.delete(policy)
    db.commit()
    return None
