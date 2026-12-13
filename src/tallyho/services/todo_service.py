from tallyho.domain.todo import Todo
from tallyho.domain.task import Task

class TodoService:
    todo: Todo | None = None
    selected_project: str | None = None
    selected_task: Task | None = None

    global_projects: set[str] = set()

    @staticmethod
    def get_all_projects(todo: Todo) -> set[str]:
        projects: set[str] = set()
        if todo:
            for task in todo.tasks:
                for project in task.projects:
                    projects.add(project)
        return projects