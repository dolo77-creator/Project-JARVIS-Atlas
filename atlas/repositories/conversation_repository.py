"""
Project JARVIS

Conversation Repository
"""

from atlas.db.models import Conversation

from .base_repository import BaseRepository


class ConversationRepository(BaseRepository):
    """
    Repository for Conversation entities.
    """

    def __init__(self, session):

        super().__init__(session)

    # --------------------------------------------------
    # Create
    # --------------------------------------------------

    def create(
        self,
        speaker: str,
        message: str,
    ) -> Conversation:

        conversation = Conversation(

            speaker=speaker,

            message=message,

        )

        return self.add(conversation)

    # --------------------------------------------------
    # Read
    # --------------------------------------------------

    def get(
        self,
        conversation_id: int,
    ) -> Conversation | None:

        return (

            self.session.query(Conversation)

            .filter(Conversation.id == conversation_id)

            .first()

        )

    # --------------------------------------------------

    def list(self) -> list[Conversation]:

        return (

            self.session.query(Conversation)

            .order_by(Conversation.id)

            .all()

        )

    # --------------------------------------------------

    def history(
        self,
        limit: int = 25,
    ) -> list[Conversation]:

        return (

            self.session.query(Conversation)

            .order_by(Conversation.created_at.desc())

            .limit(limit)

            .all()

        )

    # --------------------------------------------------

    def delete_by_id(
        self,
        conversation_id: int,
    ) -> bool:

        conversation = self.get(conversation_id)

        if conversation is None:

            return False

        self.delete(conversation)

        return True