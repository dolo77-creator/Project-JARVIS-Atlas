"""
Project JARVIS

Atlas SDK Client

Public interface for the Atlas Memory Engine.
"""

from .service import AtlasService
from .version import VERSION


class Atlas:
    """
    Public SDK for Atlas.

    Consumers of Atlas should only interact with this class.
    """

    def __init__(self):

        self._service = AtlasService()

        #
        # Repository APIs
        #

        self.projects = self._service.projects

        self.knowledge = self._service.knowledge

        self.decisions = self._service.decisions

        #
        # Memory API
        #

        self.memory = self._service.memory

    # --------------------------------------------------

    def ping(self) -> bool:

        """
        Simple connectivity test.
        """

        return True

    # --------------------------------------------------

    def version(self) -> str:

        """
        Return the current Atlas version.
        """

        return VERSION

    # --------------------------------------------------

    def close(self):

        """
        Close all Atlas resources.
        """

        self._service.close()