from PyQt6.QtWidgets import QApplication
import qdarktheme
from pathlib import Path

from tallyho.app.main_window import App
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

    TodoService.todo = Todo(str(Path.home() / "todo" / "todo.txt"))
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