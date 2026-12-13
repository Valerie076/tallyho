from PyQt6.QtWidgets import QWidget

from tallyho.domain.task import Task
from tallyho.services.todo_service import TodoService
from tallyho.ui.task import Ui_Task

class TaskWidget(QWidget, Ui_Task):
    """
    An instance of a Task UI element.
    """

    def __init__(self, task: Task) -> None:
        """
        Initialize a Task widget.

        :param task: The task to link to the widget.
        :type task: Task
        """
        super().__init__()
        self.task: Task = task
        self.setupUi(self)
        self.taskButton.setLayout(self.taskLayout.layout())
        self.update_ui()
        self.radioButton.clicked.connect(self.toggle_complete)
    
    def update_ui(self) -> None:
        """
        Update the UI of the task widget with correct values.
        """
        self.descriptionLabel.setText(self.task.desc)
        self.projectsLabel.setText(" ".join(["+" + t for t in self.task.projects]))
        self.contextsLabel.setText(" ".join(["@" + c for c in self.task.contexts]))
        self.detailsLabel.setText(self.task.details if self.task.details != None else "")
        self.thresholdLabel.setText("Threshold: " + self.task.threshold if self.task.threshold != None else "")
        self.scheduledLabel.setText("Scheduled: " + self.task.scheduled if self.task.scheduled != None else "")
        self.dueLabel.setText("Due: " + self.task.due if self.task.due != None else "")
        self.recurrenceLabel.setText(str(self.task.recurrence) if self.task.recurrence != None else "")
        self.radioButton.setChecked(self.task.get_completed())
    
    def toggle_complete(self) -> None:
        """
        Toggle the completion status of the task.
        """
        for task in TodoService.todo.tasks:
            if task.desc == self.task.desc and task.projects == self.task.projects and task.creation_date == self.task.creation_date and task.difficulty == self.task.difficulty and task.threshold == self.task.threshold and task.due == self.task.due and task.priority == self.task.priority and task.contexts == self.task.contexts:
                self.task.set_completed(not self.task.get_completed())
                task.set_completed(self.task.get_completed())
                TodoService.todo.save()