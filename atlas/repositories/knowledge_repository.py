"""
Project JARVIS

Knowledge Repository
"""

from atlas.db.models import Knowledge

from .base_repository import BaseRepository


class KnowledgeRepository(BaseRepository):
    """
    Repository for Knowledge entities.
    """

    def __init__(self, session):

        super().__init__(session)

    # --------------------------------------------------
    # Create
    # --------------------------------------------------

    def create(
        self,
        category: str,
        key: str,
        value: str,
    ) -> Knowledge:

        knowledge = Knowledge(

            category=category,

            key=key,

            value=value,

        )

        return self.add(knowledge)

    # --------------------------------------------------
    # Read
    # --------------------------------------------------

    def get(
        self,
        key: str,
    ) -> Knowledge | None:

        return (

            self.session.query(Knowledge)

            .filter(Knowledge.key == key)

            .first()

        )

    # --------------------------------------------------

    def list(self) -> list[Knowledge]:

        return (

            self.session.query(Knowledge)

            .order_by(Knowledge.id)

            .all()

        )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def search(
        self,
        text: str,
    ) -> list[Knowledge]:

        text = text.lower()

        return [

            item

            for item in self.list()

            if (
                text in item.category.lower()
                or text in item.key.lower()
                or text in item.value.lower()
            )

        ]

    # --------------------------------------------------
    # Delete
    # --------------------------------------------------

    def delete_by_key(
        self,
        key: str,
    ) -> bool:

        knowledge = self.get(key)

        if knowledge is None:

            return False

        self.delete(knowledge)

        return True