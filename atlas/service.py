"""
Project JARVIS

Atlas Service
"""

from atlas.repositories.project_repository import (
    ProjectRepository,
)


class AtlasService:

    def __init__(self):

        self.projects = ProjectRepository()