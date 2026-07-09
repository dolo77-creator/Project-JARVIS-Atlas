"""
Project JARVIS

Knowledge Memory
"""

from atlas.db.session import SessionLocal
from atlas.repositories.knowledge_repository import KnowledgeRepository


class KnowledgeMemory:
    """
    High-level knowledge memory interface.
    """

    def __init__(self):

        self.session = SessionLocal()

        self.repository = KnowledgeRepository(
            self.session
        )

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

        matches = []

        for item in self.repository.list():

            if (
                text.lower() in item.key.lower()
                or text.lower() in item.value.lower()
                or text.lower() in item.category.lower()
            ):

                matches.append(item)

        return matches