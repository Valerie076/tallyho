import os

from PyQt6.QtWidgets import QApplication
import qdarktheme
from pathlib import Path

from tallyho.app.main_window import App
from tallyho.domain.task import Task
from tallyho.domain.todo import Todo
from tallyho.services.todo_service import TodoService

# You should use a QT Stacked Widget for multiple tabs

def main() -> None:
    application: QApplication = QApplication([])
    
    # Force dark theme because it is superior
    qdarktheme.setup_theme(
        theme="dark",
        corner_shape="rounded",
        custom_colors={
            "[dark]": {
                "primary": "#cba6f7"
            }
        })
    
    # Global default font size
    font = application.font()
    font.setPointSize(12)
    application.setFont(font)

    # Create file paths
    todo_path = Path.home() / "todo" / "todo.txt"
    os.makedirs(os.path.dirname(todo_path), exist_ok=True)
    if not os.path.exists(todo_path):
        with open(todo_path, "w"):
            pass

    TodoService.todo = Todo(str(todo_path))
    TodoService.global_projects = TodoService.get_all_projects(TodoService.todo)
    if len(TodoService.global_projects) == 0:
        TodoService.todo.add_task(
            Task("project", projects=["project"], hidden=True)
        )
        TodoService.todo.save()
    TodoService.global_projects = TodoService.get_all_projects(TodoService.todo)
    TodoService.selected_project = next(iter(TodoService.global_projects)) # Get an arbitrary project
    # for task in TodoService.todo.tasks:
    #     print(str(task))
    # print("======================================")
    window = App()
    window.show()
    _ = application.exec()

if __name__ == "__main__":
    main()