"""
Project JARVIS

Atlas Service

Central service layer for Atlas.
"""

from atlas.db.session import SessionLocal

from atlas.repositories.project_repository import ProjectRepository
from atlas.repositories.knowledge_repository import KnowledgeRepository
from atlas.repositories.decision_repository import DecisionRepository


class AtlasService:
    """
    Coordinates all Atlas repositories.

    A single SQLAlchemy session is shared across all
    repositories during the lifetime of this service.
    """

    def __init__(self):

        #
        # Database Session
        #

        self.session = SessionLocal()

        #
        # Repositories
        #

        self.projects = ProjectRepository(
            self.session
        )

        self.knowledge = KnowledgeRepository(
            self.session
        )

        self.decisions = DecisionRepository(
            self.session
        )

    # --------------------------------------------------

    def close(self):

        """
        Close the active database session.
        """

        self.session.close()