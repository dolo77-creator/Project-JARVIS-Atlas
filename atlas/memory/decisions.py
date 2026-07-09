"""
Project JARVIS

Decision Memory
"""

from atlas.repositories.decision_repository import DecisionRepository


class DecisionMemory:
    """
    High-level interface for decision memory.
    """

    def __init__(
        self,
        repository: DecisionRepository,
    ):

        self.repository = repository

    # --------------------------------------------------

    def remember(
        self,
        title: str,
        rationale: str,
    ):

        return self.repository.create(

            title=title,

            rationale=rationale,

        )

    # --------------------------------------------------

    def recall(
        self,
        decision_id: int,
    ):

        return self.repository.get(decision_id)

    # --------------------------------------------------

    def list(self):

        return self.repository.list()