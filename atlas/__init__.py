"""
Project JARVIS

Atlas Memory Engine
"""

from .client import Atlas
from .version import VERSION

__version__ = VERSION

__all__ = [
    "Atlas",
]