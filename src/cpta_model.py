"""Executable core for the fictional CPTA office digital twin."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class InformationClass(str, Enum):
    MY_NUMBER = "MY_NUMBER"
    CONFIDENTIAL = "CONFIDENTIAL"
    PUBLIC_OR_ANONYMIZED = "PUBLIC_OR_ANONYMIZED"


class Role(str, Enum):
    TAX_ACCOUNTANT = "TAX_ACCOUNTANT"
    STAFF = "STAFF"
    AI_ASSISTANT = "AI_ASSISTANT"


def ai_use_allowed(information_class: InformationClass, *, enterprise_environment: bool) -> bool:
    """Return whether AI processing is allowed under the guideline model."""
    if information_class is InformationClass.MY_NUMBER:
        return False
    if information_class is InformationClass.CONFIDENTIAL:
        return enterprise_environment
    return True


@dataclass(frozen=True)
class Approval:
    approval_id: str
    target_id: str
    approver_id: str
    approver_role: Role
    decision: str

    def valid_for_external_send(self) -> bool:
        return self.approver_role is Role.TAX_ACCOUNTANT and self.decision == "APPROVED"


def can_send_externally(approval: Approval | None) -> bool:
    return approval is not None and approval.valid_for_external_send()
