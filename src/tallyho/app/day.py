from PyQt6.QtWidgets import QWidget

from tallyho.app.task import TaskWidget
from tallyho.domain.task import Task
from tallyho.services.todo_service import TodoService
from tallyho.ui.day import Ui_Day

class DayWidget(QWidget, Ui_Day):
    """
    An instance of a Day widget on the planner.
    """

    def __init__(self) -> None:
        """
        Initialize a DayWidget object.
        """
        super().__init__()
        self.setupUi(self)
        self.tasks: list[Task] = []

    def add_task(self, task: Task) -> None:
        """
        Add a task to the day on the planner.

        :param task: The task to be added.
        :type task: Task
        """
        task_widget = TaskWidget(task)
        task_widget.setMinimumHeight(120)
        self.tasksContainer.layout().addWidget(task_widget)

        # Add click functionality
        # task_widget.taskButton.clicked.connect(lambda: self.update_details(task))