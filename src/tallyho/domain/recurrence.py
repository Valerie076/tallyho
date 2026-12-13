
from typing import override

from tallyho.domain.length import Length
from tallyho.domain.weekday import Weekday

import tallies  # pyright: ignore[reportMissingTypeStubs]

class Recurrence:
    def __init__(
        self,
        domain: Length | list[Weekday],
        start: str | None = None,
        end: str = "0"
    ) -> None:
        self.domain: Length | list[Weekday] = domain
        self.start: str = start if start else tallies.get_current_date()
        self.end: str = end
    
    @override
    def __str__(self) -> str:
        out: str = ""
        if isinstance(self.domain, Length):
            out += f"r:{self.domain.interval}{self.domain.period.value} "
        else:
            weekdays: list[str] = [w.value for w in self.domain]
            out += f"r:{"".join(weekdays)} "

        out += f"start:{self.start} "
        out += f"end:{self.end}"

        return out
