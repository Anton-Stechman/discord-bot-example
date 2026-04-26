"""
Enum Classes for discord bot, allows users to Select from a dropdown
"""

from enum import Enum

class ClipType(Enum):
    """Clip types for users to hiighlight clips"""
    HIGHLIGHT = "Highlight"
    FAIL = "Fail"
    WOWSERS = "Wowsers!"
