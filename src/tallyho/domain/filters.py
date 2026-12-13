from datetime import date
from abc import ABC

from tallies.filters import Filter

from tallies import Todo

class DateFilter(Filter, ABC):
    """
    An instance of a filter specifically meant to carry a date.
    """
    @staticmethod
    def convert_to_date_if_str(d: str | date) -> date:
        """
        Convert string dates to datetime.date objects, if necessary.

        :param d: The (maybe) date string.
        :type d: str | date
        :return: A datetime.date object.
        :rtype: date
        """
        if isinstance(d, str):
            return Todo.convert_date_str_to_date(d)
        elif isinstance(d, date):
            return d

class FilterThreshold(DateFilter):
    """
    An instance of a filter for the threshold of a task.
    """
    def __init__(self, d: str | date, operator: str) -> None:
        """
        Initialize an instance of a threshold filter.

        :param d: The date of the filter in the query.
        :type d: str | date
        :param operator: The operator to apply as the filter query.
        :type operator: str
        """
        super().__init__()
        self.date: date = DateFilter.convert_to_date_if_str(d)
        self.operator: str = operator
    
class FilterScheduled(DateFilter):
    """
    An instance of a filter for the scheduled date of a task.
    """
    def __init__(self, d: str | date, operator: str) -> None:
        """
        Initialize an instance of a scheduled date filter.

        :param d: The date of the filter in the query.
        :type d: str | date
        :param operator: The operator to apply as the filter query.
        :type operator: str
        """
        super().__init__()
        self.date: date = DateFilter.convert_to_date_if_str(d)
        self.operator: str = operator
    
class FilterDue(DateFilter):
    """
    An instance of a filter for the due date of a task.
    """
    def __init__(self, d: str | date, operator: str) -> None:
        """
        Initialize an instance of a due date filter.

        :param d: The date of the filter in the query.
        :type d: str | date
        :param operator: The operator to apply as the filter query.
        :type operator: str
        """
        super().__init__()
        self.date: date = DateFilter.convert_to_date_if_str(d)
        self.operator: str = operator

class FilterDifficulty(Filter):
    """
    An instance of a filter for the difficulty of a task.
    """
    def __init__(self, difficulty: float, operator: str) -> None:
        """
        Initialize an instance of a difficulty filter.

        :param difficulty: The difficulty value of the filter in the query.
        :type difficulty: float
        :param operator: The operator to apply as the filter query.
        :type operator: str
        """
        super().__init__()
        self.difficulty: float = difficulty
        self.operator: str = operator