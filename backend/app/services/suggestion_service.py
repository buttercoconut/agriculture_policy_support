"""
Suggestion service handling policy suggestion logic.
"""
from typing import List
from .models.policy import Policy
from .models.suggestion import Suggestion

class SuggestionService:
    def __init__(self, db):
        self.db = db

    def submit_suggestion(self, suggestion: Suggestion) -> Suggestion:
        # Basic validation
        if not suggestion.policy_id:
            raise ValueError("policy_id is required")
        # Persist suggestion
        self.db.add(suggestion)
        self.db.commit()
        self.db.refresh(suggestion)
        return suggestion

    def get_suggestions_for_policy(self, policy_id: int) -> List[Suggestion]:
        return self.db.query(Suggestion).filter(Suggestion.policy_id == policy_id).all()
