"""
Project JARVIS

Decision Repository
"""

from atlas.db.models import Decision

from .base_repository import BaseRepository


class DecisionRepository(BaseRepository):
    """
    Repository for Decision entities.
    """

    def __init__(self, session):

        super().__init__(session)

    # --------------------------------------------------
    # Create
    # --------------------------------------------------

    def create(
        self,
        title: str,
        rationale: str,
    ) -> Decision:

        decision = Decision(

            title=title,

            rationale=rationale,

        )

        return self.add(decision)

    # --------------------------------------------------
    # Read
    # --------------------------------------------------

    def get(
        self,
        decision_id: int,
    ) -> Decision | None:

        return (

            self.session.query(Decision)

            .filter(Decision.id == decision_id)

            .first()

        )

    # --------------------------------------------------

    def list(self) -> list[Decision]:

        return (

            self.session.query(Decision)

            .order_by(Decision.id)

            .all()

        )

    # --------------------------------------------------
    # Delete
    # --------------------------------------------------

    def delete_by_id(
        self,
        decision_id: int,
    ) -> bool:

        decision = self.get(decision_id)

        if decision is None:

            return False

        self.delete(decision)

        return True