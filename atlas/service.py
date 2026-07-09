"""
Project JARVIS

Atlas Service

Central service layer for the Atlas SDK.
"""

from atlas.db.session import SessionLocal

from atlas.repositories.project_repository import ProjectRepository
from atlas.repositories.knowledge_repository import KnowledgeRepository
from atlas.repositories.decision_repository import DecisionRepository

from atlas.memory.memory import Memory


class AtlasService:
    """
    Central Atlas service.

    Owns a single SQLAlchemy session and coordinates all
    repositories and higher-level services.
    """

    def __init__(self):

        #
        # Shared database session
        #

        self.session = SessionLocal()

        #
        # Repository Layer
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

        #
        # Memory API
        #

        self.memory = Memory(
            knowledge_repository=self.knowledge,
            decision_repository=self.decisions,
        )

    # --------------------------------------------------

    def close(self):

        """
        Close the active database session.
        """

        self.session.close()