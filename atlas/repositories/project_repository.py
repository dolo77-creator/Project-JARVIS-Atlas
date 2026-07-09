"""
Project JARVIS

Project Repository
"""

from atlas.db.models import Project
from atlas.db.session import SessionLocal


class ProjectRepository:
    """
    Repository for Project records.
    """

    def create(
        self,
        name: str,
        description: str = "",
    ) -> Project:

        with SessionLocal() as session:

            project = Project(

                name=name,

                description=description,

            )

            session.add(project)

            session.commit()

            session.refresh(project)

            return project

    def list(self):

        with SessionLocal() as session:

            return session.query(Project).all()