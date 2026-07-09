"""
Project JARVIS

Project Repository
"""

from atlas.db.models import Project

from .base_repository import BaseRepository


class ProjectRepository(BaseRepository):
    """
    Repository for Project entities.
    """

    def __init__(self, session):

        super().__init__(session)

    # --------------------------------------------------
    # Create
    # --------------------------------------------------

    def create(
        self,
        name: str,
        description: str = "",
    ) -> Project:

        project = Project(

            name=name,

            description=description,

        )

        return self.add(project)

    # --------------------------------------------------
    # Read
    # --------------------------------------------------

    def get(
        self,
        project_id: int,
    ) -> Project | None:

        return (

            self.session.query(Project)

            .filter(Project.id == project_id)

            .first()

        )

    # --------------------------------------------------

    def list(self) -> list[Project]:

        return (

            self.session.query(Project)

            .order_by(Project.id)

            .all()

        )

    # --------------------------------------------------
    # Delete
    # --------------------------------------------------

    def delete_by_id(
        self,
        project_id: int,
    ) -> bool:

        project = self.get(project_id)

        if project is None:

            return False

        self.delete(project)

        return True