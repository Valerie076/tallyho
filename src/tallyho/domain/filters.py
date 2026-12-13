from datetime import date
from abc import ABC

from tallies.filters import Filter

from tallies import Todo

class DateFilter(Filter, ABC):
    @staticmethod
    def convert_to_date_if_str(d: str | date) -> date:
        if isinstance(d, str):
            return Todo.convert_date_str_to_date(d)
        elif isinstance(d, date):
            return d

class FilterThreshold(DateFilter):
    def __init__(self, d: str | date, operator: str) -> None:
        super().__init__()
        self.date: date = DateFilter.convert_to_date_if_str(d)
        self.operator: str = operator
    
class FilterScheduled(DateFilter):
    def __init__(self, d: str | date, operator: str) -> None:
        super().__init__()
        self.date: date = DateFilter.convert_to_date_if_str(d)
        self.operator: str = operator
    
class FilterDue(DateFilter):
    def __init__(self, d: str | date, operator: str) -> None:
        super().__init__()
        self.date: date = DateFilter.convert_to_date_if_str(d)
        self.operator: str = operator

class FilterDifficulty(Filter):
    def __init__(self, difficulty: float, operator: str) -> None:
        super().__init__()
        self.difficulty: float = difficulty
        self.operator: str = operator