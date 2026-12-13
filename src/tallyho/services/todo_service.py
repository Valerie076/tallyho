from tallyho.domain.todo import Todo
from tallyho.domain.task import Task

class TodoService:
    """
    A service to manage the data relating to the global todo object.
    """

    todo: Todo | None = None
    selected_project: str | None = None
    selected_task: Task | None = None

    global_projects: set[str] = set()

    @staticmethod
    def get_all_projects(todo: Todo) -> set[str]:
        """
        Return a set of all projects in a todo object.

        :param todo: The todo object to search in.
        :type todo: Todo
        :return: The set of all projects.
        :rtype: set[str]
        """
        projects: set[str] = set()
        if todo:
            for task in todo.tasks:
                for project in task.projects:
                    projects.add(project)
        return projects