"""
Project JARVIS

Conversation Memory
"""

from atlas.repositories.conversation_repository import (
    ConversationRepository,
)


class ConversationMemory:
    """
    High-level interface for conversation memory.
    """

    def __init__(
        self,
        repository: ConversationRepository,
    ):

        self.repository = repository

    # --------------------------------------------------

    def add(
        self,
        speaker: str,
        message: str,
    ):

        return self.repository.create(

            speaker=speaker,

            message=message,

        )

    # --------------------------------------------------

    def history(
        self,
        limit: int = 25,
    ):

        return self.repository.history(limit)

    # --------------------------------------------------

    def list(self):

        return self.repository.list()