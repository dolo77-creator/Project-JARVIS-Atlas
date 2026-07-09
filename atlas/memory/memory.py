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

    def __init__(self):

        self.knowledge = KnowledgeMemory()

        self.decisions = DecisionMemory()

        self.conversations = ConversationMemory()

    # --------------------------------------------------

    def remember(self, **kwargs):

        return self.knowledge.remember(**kwargs)

    # --------------------------------------------------

    def recall(self, key):

        return self.knowledge.recall(key)

    # --------------------------------------------------

    def search(self, text):

        return self.knowledge.search(text)