"""
Project JARVIS

Base Repository

Provides common CRUD helper functionality shared by
all Atlas repositories.
"""

from sqlalchemy.orm import Session


class BaseRepository:
    """
    Base repository providing common database helpers.
    """

    def __init__(self, session: Session):

        self.session = session

    # --------------------------------------------------
    # Persistence
    # --------------------------------------------------

    def add(self, entity):

        """
        Add an entity to the database.
        """

        self.session.add(entity)

        self.session.commit()

        self.session.refresh(entity)

        return entity

    # --------------------------------------------------

    def delete(self, entity):

        """
        Delete an entity.
        """

        self.session.delete(entity)

        self.session.commit()

    # --------------------------------------------------

    def commit(self):

        """
        Commit pending changes.
        """

        self.session.commit()

    # --------------------------------------------------

    def rollback(self):

        """
        Roll back the current transaction.
        """

        self.session.rollback()