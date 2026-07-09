"""
Project JARVIS

Atlas Client
"""

from .service import AtlasService


class Atlas:

    def __init__(self):

        self._service = AtlasService()

        self.projects = self._service.projects

    def ping(self):

        return True

    def version(self):

        return "1.0.0"