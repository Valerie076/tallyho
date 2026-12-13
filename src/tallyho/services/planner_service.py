from datetime import date, timedelta

from tallies.priority import Priority
from tallies.filters import *

from tallyho.domain.filters import *
from tallyho.domain.task import Task
from tallyho.domain.todo import Todo

class PlannerService:
    """
    A service to manage data regarding the planner.
    """
    
    @staticmethod
    def generate_planner(todo: Todo, tasks_per_day: int = 3, duration: int = 7) -> dict[date, list[Task]]:
        """
        Generate a planner for a todo object.

        :param todo: The todo object to generate a planner for.
        :type todo: Todo
        :param tasks_per_day: The target number of tasks for each day, defaults to 3
        :type tasks_per_day: int, optional
        :param duration: The number of days into the future to generate a planner for, defaults to 7
        :type duration: int, optional
        :return: A dictionary of the day and each task scheduled to be completed on that day.
        :rtype: dict[date, list[Task]]
        """
        p: dict[date, list[Task]] = { }

        planner: list[Task] = []

        days: list[date] = [date.today() + timedelta(days=i) for i in range(duration)]
        for day in days:
            p[day] = []

        # PASS 1 - 
        past_due = todo.filter(FilterDue(days[0], "<"))
        for task in past_due:
            task.scheduled = str(days[0])
            p[days[0]].append(task)
            planner.append(task)
        
        for i in range(len(days)):
            due = todo.filter(FilterDue(days[i], "=="))
            # Today
            if i == 0:
                for task in due:
                    task.scheduled = str(days[i])
                    p[days[i]].append(task)
                    planner.append(task)
            else:
                sort = sorted(due, key=lambda task: task.priority.value) # Sort by priority
                for task in sort:
                    # # Since it is sorted, if we ever hit a none priority, there will be no more
                    # if task.priority != Priority.NONE:
                    # If no threshold, assume today
                    if task.threshold != None:
                        thresh = Todo.convert_date_str_to_date(task.threshold)
                    else:
                        thresh = days[0]
                    
                    # If the task is available and the previous day has not reached limit, move to prev day
                    # Continue checking days until reaching current check day
                    for j in range(i + 1):
                        if j == i:
                            task.scheduled = str(days[j])
                            p[days[j]].append(task)
                            planner.append(task)
                            break
                        # elif thresh <= days[j] and len(Todo.filter_tasks(planner, FilterScheduled(days[j], "=="))) < tasks_per_day:
                        elif thresh <= days[j] and len(p[days[j]]) < tasks_per_day:
                            task.scheduled = str(days[j])
                            p[days[j]].append(task)
                            planner.append(task)
                            break
                    # else:
                    #     break
        
        # PASS 2

        # for t in planner:
        #     print(str(t))
        # print("=================")
        # for key, value in p.items():
        #     print(f"{str(key)}: {" || ".join([str(v) for v in value])}")
        return p