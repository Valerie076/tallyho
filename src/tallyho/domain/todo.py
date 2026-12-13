import re

import tallies  # pyright: ignore[reportMissingTypeStubs]

from tallyho.domain.filters import *
from tallyho.domain.length import Length
from tallyho.domain.period import Period
from tallyho.domain.recurrence import Recurrence
from tallyho.domain.task import Task
from tallyho.domain.weekday import Weekday

class Todo:
    tasks: list[Task] = []
    
    def __init__(self, file: str) -> None:
        self.file: str = file

        with open(file, "r") as f:
            for line in f.readlines():
                parse: Task | None = self.__parse_line(line)
                if parse:
                    self.add_task(parse)
    
    def save(self) -> None:
        with open(self.file, "w") as f:
            for task in self.tasks:
                _ = f.write(str(task) + "\n")

    def __parse_line(self, line: str) -> Task | None:
        task: Task = Task("")

        parts: list[str] = line.split()
        
        # Is the task completed
        if parts[0] == "x":
            task.__completed = True  # pyright: ignore[reportPrivateUsage]
            _ = parts.pop(0)
        
        # Is the task prioritized
        if "(" in parts[0]:
            if parts[0][1].isupper() and parts[0][1].isalpha():
                task.priority = tallies.Priority[parts[0][1]]
            _ = parts.pop(0)
        else:
            task.priority = tallies.Priority.NONE

        # If it has 1 date, assume creation date, if it has 2 dates, it is both 
        date1_match: re.Match[str] | None = re.match(r"\d{4}-\d{2}-\d{2}", parts[0])
        date2_match: re.Match[str] | None = re.match(r"\d{4}-\d{2}-\d{2}", parts[1])

        # If two dates
        if date1_match and date2_match:
            task.completion_date = parts[0]
            task.creation_date = parts[1]
            _ = parts.pop(0)
            _ = parts.pop(0)
        
        # If one date
        elif date1_match and date2_match is None:
            task.creation_date = parts[0]
            _ = parts.pop(0)
        
        # What projects are specified
        projects: list[str] = re.findall(r"\+(\S+)", line)
        if projects:
            for proj in projects:
                task.projects.append(proj)
                _ = parts.remove("+" + proj)

        # What contexts are specified
        contexts: list[str] = re.findall(r"@(\S+)", line)
        if contexts:
            for ctx in contexts:
                task.contexts.append(ctx)
                _ = parts.remove("@" + ctx)
        
        # What special tags are specified
        tags: dict[str, str] = {}
        tags_list: list[str] = re.findall(r"([^\s:]+):(\S+)", line)
        links: list[str] = []
        for tag in tags_list:
            # Check for links
            if tag[0] == "link":
                links.append(tag[1])
            else:
                tags[tag[0]] = tag[1]
            
            _ = parts.remove(tag[0] + ":" + tag[1])
        
        # Sort through tags for extension keywords
        final_tags: dict[str, str] = {}
        for key, value in tags.items():
            match key:
                case "due":
                    task.due = value
                case "t":
                    task.threshold = value
                case "s":
                    task.scheduled = value
                case "r":
                    digits: str = ""
                    for char in value:
                        if char.isdigit():
                            digits += char
                    
                    if len(digits) > 0:
                        task.recurrence = Recurrence(
                            Length(
                                int(digits),
                                Period(value[len(digits):])
                            ),
                            # tags["start"],
                            # tags["end"]
                            "",
                            ""
                        )
                    else:
                        weekdays = [Weekday(char) for char in list(value)]
                        task.recurrence = Recurrence(
                            weekdays,
                            # tags["start"],
                            # tags["end"]
                            "",
                            ""
                        )
                case "len":
                    digits_l: str = ""
                    for char in value:
                        if char.isdigit():
                            digits_l += char
                    
                    task.length = Length(
                        int(digits_l),
                        Period(value[len(digits_l):])
                    )
                case "d":
                    task.difficulty = float(value)
                case "h":
                    task.hidden = bool(value)
                case "start":
                    pass
                case "end":
                    pass
                case _:
                    final_tags[key] = value

        task.tags = final_tags

        # Description
        if "|" in parts:
            total: str = " ".join(parts)
            desc, details = total.split("|")
            task.desc = desc
            task.details = details
        else:
            task.desc = " ".join(parts)

        return task

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)
        self.save()

    def create_task(
        self,
        desc: str = "Task",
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
    ) -> Task:
        task = Task(
            desc,
            creation_date,
            completion_date,
            priority,
            projects,
            contexts,
            tags,
            completed,
            due,
            threshold,
            scheduled,
            recurrence,
            length,
            difficulty,
            details,
            links,
            hidden
        )

        self.tasks.append(task)
        self.save()
        return task
    
    def complete_task_by_index(self, index: int) -> None:
        self.tasks[index].complete_task()
        self.save()
    
    def complete_task(self, task: Task) -> None:
        task.complete_task()
        self.save()
        
    def search_by_desc(self, query: str, case_sensitive: bool = False) -> list[Task] | None:
        result: list[Task] = [task for task in self.tasks if query in task.desc] if case_sensitive \
                        else [task for task in self.tasks if query.upper() in task.desc.upper()]
        return sorted(result, key=lambda t: t.desc)

    @staticmethod
    def filter_tasks(tasks: list[Task], *args: tallies.Filter) -> list[Task]:
        out: list[Task] = tasks
        for filter in args:
            if isinstance(filter, tallies.FilterPriority):
                out = out
                # return [task for task in out if task.priority]
            elif isinstance(filter, tallies.FilterProjects):
                if "/" in filter.value:
                    if "/~uncategorized~" in filter.value:
                        out = [task for task in out if filter.value[:filter.value.index("/")] in task.projects]
                    else:
                        out = [task for task in out if filter.value in task.projects]
                else:
                    t: list[Task] = []
                    for task in out:
                        for project in task.projects:
                            if "/" in project and project[:project.index("/")] == filter.value:
                                t.append(task)
                            else:
                                if project == filter.value:
                                    t.append(task)
                    out = t
            elif isinstance(filter, tallies.FilterContexts):
                out = [task for task in out if filter.value in task.contexts]
            elif isinstance(filter, FilterThreshold):
                match filter.operator:
                    case ">=":
                        out = [task for task in out if (task.threshold and Todo.convert_date_str_to_date(task.threshold) >= filter.date) or task.threshold == None]
                    case ">":
                        out = [task for task in out if (task.threshold and Todo.convert_date_str_to_date(task.threshold) > filter.date) or task.threshold == None]
                    case "<=":
                        out = [task for task in out if (task.threshold and Todo.convert_date_str_to_date(task.threshold) <= filter.date) or task.threshold == None]
                    case "<":
                        out = [task for task in out if (task.threshold and Todo.convert_date_str_to_date(task.threshold) < filter.date) or task.threshold == None]
                    case "==":
                        out = [task for task in out if (task.threshold and Todo.convert_date_str_to_date(task.threshold) == filter.date) or task.threshold == None]
                    case "!=":
                        out = [task for task in out if (task.threshold and Todo.convert_date_str_to_date(task.threshold) != filter.date) or task.threshold == None]
                    case _:
                        out = out
            elif isinstance(filter, FilterScheduled):
                match filter.operator:
                    case ">=":
                        out = [task for task in out if task.scheduled and Todo.convert_date_str_to_date(task.scheduled) >= filter.date]
                    case ">":
                        out = [task for task in out if task.scheduled and Todo.convert_date_str_to_date(task.scheduled) > filter.date]
                    case "<=":
                        out = [task for task in out if task.scheduled and Todo.convert_date_str_to_date(task.scheduled) <= filter.date]
                    case "<":
                        out = [task for task in out if task.scheduled and Todo.convert_date_str_to_date(task.scheduled) < filter.date]
                    case "==":
                        out = [task for task in out if task.scheduled and Todo.convert_date_str_to_date(task.scheduled) == filter.date]
                    case "!=":
                        out = [task for task in out if task.scheduled and Todo.convert_date_str_to_date(task.scheduled) != filter.date]
                    case _:
                        out = out
            elif isinstance(filter, FilterDue):
                match filter.operator:
                    case ">=":
                        out = [task for task in out if task.due and Todo.convert_date_str_to_date(task.due) >= filter.date]
                    case ">":
                        out = [task for task in out if task.due and Todo.convert_date_str_to_date(task.due) > filter.date]
                    case "<=":
                        out = [task for task in out if task.due and Todo.convert_date_str_to_date(task.due) <= filter.date]
                    case "<":
                        out = [task for task in out if task.due and Todo.convert_date_str_to_date(task.due) < filter.date]
                    case "==":
                        out = [task for task in out if task.due and Todo.convert_date_str_to_date(task.due) == filter.date]
                    case "!=":
                        out = [task for task in out if task.due and Todo.convert_date_str_to_date(task.due) != filter.date]
                    case _:
                        out = out
            elif isinstance(filter, FilterDifficulty):
                match filter.operator:
                    case ">=":
                        out = [task for task in out if task.difficulty and task.difficulty >= filter.difficulty]
                    case ">":
                        out = [task for task in out if task.difficulty and task.difficulty > filter.difficulty]
                    case "<=":
                        out = [task for task in out if task.difficulty and task.difficulty <= filter.difficulty]
                    case "<":
                        out = [task for task in out if task.difficulty and task.difficulty < filter.difficulty]
                    case "==":
                        out = [task for task in out if task.difficulty and task.difficulty == filter.difficulty]
                    case "!=":
                        out = [task for task in out if task.difficulty and task.difficulty != filter.difficulty]
                    case _:
                        out = out
            elif isinstance(filter, tallies.FilterHidden):
                out = [task for task in out if (task.hidden and filter.value) or (task.hidden == None and not filter.value)]

        return out
    
    def filter(self, *args: tallies.Filter) -> list[Task]:
        return self.filter_tasks(self.tasks, *args)
        
    @staticmethod
    def convert_date_str_to_date(date_str: str) -> date:
        year, month, day = list(map(int, date_str.split("-")))
        return date(year, month, day)