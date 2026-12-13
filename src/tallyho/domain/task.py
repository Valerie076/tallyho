from typing import override

import tallies  # pyright: ignore[reportMissingTypeStubs]

from tallyho.domain.length import Length
from tallyho.domain.recurrence import Recurrence

class Task(tallies.Task):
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