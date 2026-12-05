from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ImprovementStatus(str, Enum):
    PROPOSED = "proposed"
    TESTING = "testing"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


@dataclass(frozen=True)
class Proposal:
    name: str
    reason: str
    expected_effect: str


class ImprovementLoop:
    """Stores a proposal and never applies code changes without external approval."""

    def __init__(self, audit) -> None:
        self.audit = audit

    def propose(self, proposal: Proposal) -> str:
        return self.audit.record(
            "improvement_proposed",
            {
                "name": proposal.name,
                "reason": proposal.reason,
                "expected_effect": proposal.expected_effect,
                "status": ImprovementStatus.PROPOSED.value,
            },
        )

    def reject(self, proposal_id: str, reason: str) -> None:
        self.audit.record(
            "improvement_rejected",
            {"proposal_id": proposal_id, "reason": reason},
        )

    def accept(self, proposal_id: str) -> None:
        self.audit.record(
            "improvement_accepted",
            {"proposal_id": proposal_id},
        )
