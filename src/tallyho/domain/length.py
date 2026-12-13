
from typing import override

from tallyho.domain.period import Period

class Length:
    """
    An instance of a length object used for lengths of time.
    """
    def __init__(
        self,
        interval: int,
        period: Period
    ) -> None:
        """
        Initialize an instance of a length object.

        :param interval: The interval the length uses.
        :type interval: int
        :param period: The period the length uses.
        :type period: Period
        """
        self.interval: int = interval
        self.period: Period = period
    
    @override
    def __str__(self) -> str:
        """
        Format the length in plain text.

        :return: The formatted string.
        :rtype: str
        """
        return f"{self.interval}{self.period.value}"
