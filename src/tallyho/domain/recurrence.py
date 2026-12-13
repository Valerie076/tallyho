
from typing import override

from tallyho.domain.length import Length
from tallyho.domain.weekday import Weekday

import tallies  # pyright: ignore[reportMissingTypeStubs]

class Recurrence:
    """
    An instance of a recurrence object, used for recurring tasks.
    """
    def __init__(
        self,
        domain: Length | list[Weekday],
        start: str | None = None,
        end: str = "0"
    ) -> None:
        """
        Initialize an instance of a recurrence object.

        :param domain: The base unit to use for the recurrence.
        :type domain: Length | list[Weekday]
        :param start: The start date for the recurrence, defaults to None
        :type start: str | None, optional
        :param end: The number of times the event should occur, defaults to "0"
        :type end: str, optional
        """
        self.domain: Length | list[Weekday] = domain
        self.start: str = start if start else tallies.get_current_date()
        self.end: str = end
    
    @override
    def __str__(self) -> str:
        """
        Format the recurrence in plain text.

        :return: The string.
        :rtype: str
        """
        out: str = ""
        if isinstance(self.domain, Length):
            out += f"r:{self.domain.interval}{self.domain.period.value} "
        else:
            weekdays: list[str] = [w.value for w in self.domain]
            out += f"r:{"".join(weekdays)} "

        out += f"start:{self.start} "
        out += f"end:{self.end}"

        return out
