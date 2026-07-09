"""
Project JARVIS

Unified Memory API
"""

from .knowledge import KnowledgeMemory
from .decisions import DecisionMemory
from .conversations import ConversationMemory


class Memory:
    """
    Public Atlas Memory API.

    All memory operations pass through here.
    """

    def __init__(
        self,
        knowledge_repository,
        decision_repository,
        conversation_repository,
    ):

        #
        # Memory Services
        #

        self.knowledge = KnowledgeMemory(
            knowledge_repository
        )

        self.decisions = DecisionMemory(
            decision_repository
        )

        self.conversations = ConversationMemory(
            conversation_repository
        )

    # --------------------------------------------------
    # Knowledge
    # --------------------------------------------------

    def remember(self, **kwargs):

        return self.knowledge.remember(**kwargs)

    # --------------------------------------------------

    def recall(self, key):

        return self.knowledge.recall(key)

    # --------------------------------------------------

    def search(self, text):

        return self.knowledge.search(text)