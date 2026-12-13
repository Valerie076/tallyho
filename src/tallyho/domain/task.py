from typing import override

import tallies  # pyright: ignore[reportMissingTypeStubs]

from tallyho.domain.length import Length
from tallyho.domain.recurrence import Recurrence

class Task(tallies.Task):
    """A class representing a single Tallyho task."""
    def __init__(
        self,
        desc: str,
        creation_date: str | None = None,
        completion_date: str | None = None,
        priority: tallies.Priority = tallies.Priority.NONE,
        projects: list[str] | None = None,
        contexts: list[str] | None = None,
        tags: dict[str, str] | None = None,
        completed: bool = False,
        due: str | None = None,
        threshold: str | None = None,
        scheduled: str | None = None,
        recurrence: Recurrence | None = None,
        length: Length | None = None,
        difficulty: float | None = None,
        details: str | None = None,
        links: list[str] | None = None,
        hidden: bool | None = None
    ) -> None:
        """
        Initialize a Task object.

        :param desc: Description of the task
        :type desc: str
        :param creation_date: Date of creation in format YYYY-MM-DD, defaults to current system day
        :type creation_date: str | None, optional
        :param completion_date: Date of task completion, defaults to None. A provided value implicates completed true
        :type completion_date: str | None, optional
        :param priority: Priority of task, defaults to None
        :type priority: Priority | None, optional
        :param projects: Projects the task is a subtask of, defaults to None
        :type projects: list[str] | None, optional
        :param contexts: Contexts the task exists in, defaults to None
        :type contexts: list[str] | None, optional
        :param tags: Custom data tags for the task, defaults to None
        :type tags: dict[str, str] | None, optional
        :param completed: Whether or not the task is completed, defaults to False
        :type completed: bool, optional
        :param due: The date the task is due, defaults to None
        :type due: str | None, optional
        :param threshold: The date the task becomes available to complete, defaults to None
        :type threshold: str | None, optional
        :param scheduled: The date the task is scheduled to be completed, defaults to None
        :type scheduled: str | None, optional
        :param recurrence: How often the event occurs, defaults to None
        :type recurrence: Recurrence | None, optional
        :param length: The length of time it takes to complete the task, defaults to None
        :type length: Length | None, optional
        :param difficulty: How difficult the task is, from 0 to 1, defaults to None
        :type difficulty: float | None, optional
        :param details: Long-form description of the event, defaults to None
        :type details: str | None, optional
        :param links: Links relevant to the task, defaults to None
        :type links: list[str] | None, optional
        :param hidden: Whether the task should be hidden. Used mainly internally to hide project roots, defaults to None
        :type hidden: bool | None, optional
        """
        super().__init__(desc, creation_date, completion_date, priority, projects, contexts, tags, completed)
        self.due: str | None = due
        self.threshold: str | None = threshold
        self.scheduled: str | None = scheduled
        self.recurrence: Recurrence | None = recurrence
        self.length: Length | None = length
        self.difficulty: float | None = difficulty
        self.details: str | None = details
        self.links: list[str] | None = links
        self.hidden: bool | None = hidden
    
    @override
    def __str__(self) -> str:
        """
        Returns a properly-formatted todo.txt string.

        :return: todo.txt string
        :rtype: str
        """
        out: str = super().__str__()

        if out[-1] != " ":
            out += " "

        out += f"due:{self.due} " if self.due else ""

        out += f"t:{self.threshold} " if self.threshold else ""

        out += f"s:{self.scheduled} " if self.scheduled else ""

        if self.recurrence:
            out += str(self.recurrence) + " "

        out += f"len:{self.length} " if self.length else ""

        out += f"d:{self.difficulty} " if self.difficulty else ""

        out += f"h:{str(self.hidden).lower()} " if self.hidden else ""

        if self.links:
            for link in self.links:
                out += f"link:{link} "
        
        desc_loc = out.find(self.desc) + len(self.desc)
        out = out[:desc_loc].strip() + " | " + self.details.strip() + " " + out[desc_loc:].strip() + " " if self.details else out

        return out.strip()