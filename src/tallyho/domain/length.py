
from typing import override

from tallyho.domain.period import Period

class Length:
    def __init__(
        self,
        interval: int,
        period: Period
    ) -> None:
        self.interval: int = interval
        self.period: Period = period
    
    @override
    def __str__(self) -> str:
        return f"{self.interval}{self.period.value}"
