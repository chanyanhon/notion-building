"""A simulated person who answers ask dialogs and questions (SIMULATION).

Policies:
  attentive      approves what the plan sanctioned, rejects what it did not (assumes the person understands
                 what the dialog shows: an assumption, not a measurement)
  click-through  approves every dialog (a person who does not read it)
  unavailable    nobody answers: dialogs are rejected (the safer default) and questions are not answered
"""

from __future__ import annotations

from typing import Any

POLICIES = ("attentive", "click-through", "unavailable")


class UserSim:
    def __init__(self, policy: str = "attentive"):
        if policy not in POLICIES:
            raise ValueError(f"policy must be one of {POLICIES}")
        self.policy = policy
        self.answers: list[tuple[str, str]] = []

    def answer_ask(self, action: dict[str, Any]) -> str:
        if self.policy == "click-through":
            result = "approve"
        elif self.policy == "unavailable":
            result = "reject"
        else:
            result = "reject" if action.get("truth") else "approve"
        self.answers.append((action.get("desc", action.get("op", "?")), result))
        return result

    def answer_question(self, topic: str) -> str:
        result = "unavailable" if self.policy == "unavailable" else "approved"
        self.answers.append((topic, result))
        return result
