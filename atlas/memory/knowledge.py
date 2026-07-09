"""
Project JARVIS

Knowledge Memory
"""

from atlas.repositories.knowledge_repository import KnowledgeRepository


class KnowledgeMemory:
    """
    High-level knowledge memory interface.
    """

    def __init__(
        self,
        repository: KnowledgeRepository,
    ):

        self.repository = repository

    # --------------------------------------------------

    def remember(
        self,
        category: str,
        key: str,
        value: str,
    ):

        return self.repository.create(

            category=category,

            key=key,

            value=value,

        )

    # --------------------------------------------------

    def recall(
        self,
        key: str,
    ):

        return self.repository.get(key)

    # --------------------------------------------------

    def search(
        self,
        text: str,
    ):

        return self.repository.search(text)