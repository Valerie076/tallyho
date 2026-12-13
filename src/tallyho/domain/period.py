
from enum import Enum

class Period(Enum):
    """
    Time period specifications.
    """
    SECOND = "s"
    MINUTE = "m"
    HOUR = "h"
    DAY = "d"
    WEEK = "w"
    MONTH = "M"
    YEAR = "y"