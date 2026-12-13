from typing import Any

from PyQt6.QtCore import QDate, QModelIndex, QSize, Qt
from PyQt6.QtGui import QStandardItem, QStandardItemModel
from PyQt6.QtWidgets import QMainWindow
from tallies import Todo
from tallies.priority import *
from tallies.filters import *

from tallyho.app.day import DayWidget
from tallyho.domain.task import Task
from tallyho.services.planner_service import PlannerService
from tallyho.services.todo_service import TodoService
from tallyho.ui.main_window import Ui_Tallyho
from tallyho.app.task import TaskWidget

class App(QMainWindow, Ui_Tallyho):
    """
    An instance of the main App.
    """

    UNCATEGORIZED: str = "~uncategorized~"

    def __init__(self) -> None:
        """
        Initialize an instance of the App.
        """
        super().__init__()
        self.setupUi(self)

        self.update_project_tree()

        self.update_task_list()

        self.update_planner()

        self.descriptionEdit.editingFinished.connect(lambda: self.update_todo("desc", self.descriptionEdit.text()))
        self.detailsTextEdit.textChanged.connect(lambda: self.update_todo("details", self.detailsTextEdit.toPlainText()))

        self.creationDateEdit.dateChanged.connect(lambda: self.update_todo("creation_date", self.creationDateEdit.date().toString(Qt.DateFormat.ISODate)))
        self.thresholdDateEdit.dateChanged.connect(lambda: self.update_todo("threshold", self.thresholdDateEdit.date().toString(Qt.DateFormat.ISODate)))
        self.scheduledDateEdit.dateChanged.connect(lambda: self.update_todo("scheduled", self.scheduledDateEdit.date().toString(Qt.DateFormat.ISODate)))
        self.dueDateEdit.dateChanged.connect(lambda: self.update_todo("due", self.dueDateEdit.date().toString(Qt.DateFormat.ISODate)))
        self.completionDateEdit.dateChanged.connect(lambda: self.update_todo("completion_date", self.completionDateEdit.date().toString(Qt.DateFormat.ISODate)))
        
        self.projectsLineEdit.editingFinished.connect(lambda: self.update_todo("projects", self.projectsLineEdit.text().split(" ")))
        self.contextsLineEdit.editingFinished.connect(lambda: self.update_todo("contexts", self.contextsLineEdit.text().split(" ")))

        self.lengthLineEdit.editingFinished.connect(lambda: self.update_todo("length", self.lengthLineEdit.text()))
        self.difficultyLineEdit.editingFinished.connect(lambda: self.update_todo("difficulty", self.difficultyLineEdit.text()))
        self.linksLineEdit.editingFinished.connect(lambda: self.update_todo("links", self.linksLineEdit.text().split(",")))
        self.hiddenCheckBox.toggled.connect(lambda checked: self.update_todo("hidden", checked))

    def update_project_tree(self) -> None:
        """
        Update the left sidebar's project tree contents.
        """
        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(["Project", "Task Count"])

        # Create dummy tasks
        unaccounted_projects: list[str] = list(TodoService.global_projects)
        for task in TodoService.todo.filter(FilterHidden(True)):
            for project in TodoService.global_projects:
                if project in unaccounted_projects and task.desc == project:
                    unaccounted_projects.remove(project)
        
        for unaccounted_project in unaccounted_projects:
            TodoService.todo.create_task(
                desc=unaccounted_project,
                projects=[unaccounted_project],
                hidden=True
            )

        # Parent projects
        for parent_project in set([project[:project.index("/")] for project in TodoService.global_projects if "/" in project] + [project for project in TodoService.global_projects if "/" not in project]):
            parent_item = QStandardItem(parent_project)

            # Calculate task count
            parent_count: int = len([task for task in TodoService.todo.filter(FilterProjects(parent_project)) if not task.hidden])
            uncategorized_count: int = parent_count
            parent_item_desc = QStandardItem(str(parent_count))
            model.appendRow([parent_item, parent_item_desc])
        
            # Child projects
            for child_project in [project[project.index("/") + 1:] for project in TodoService.global_projects if f"{parent_project}/" in project]:
                child_item = QStandardItem(child_project)
                
                # Calculate task count
                child_count: int = len([task for task in TodoService.todo.filter(FilterProjects(parent_project + "/" + child_project)) if not task.hidden])
                uncategorized_count -= child_count
                child_item_desc = QStandardItem(str(child_count))
                parent_item.appendRow([child_item, child_item_desc])
            
            # Uncategorized
            uncategorized_item = QStandardItem(self.UNCATEGORIZED)
            uncategorized_item_desc = QStandardItem(str(uncategorized_count))
            parent_item.appendRow([uncategorized_item, uncategorized_item_desc])

        self.projectsTree.setModel(model)
        self.projectsTree.setColumnWidth(0, 230)
        self.projectsTree.setColumnWidth(1, 30)
        self.projectsTree.expandAll()

        self.projectsTree.selectionModel().currentChanged.connect(self.on_project_changed)

    def update_task_list(self) -> None:
        """
        Update the main task list when switching projects.
        """
        self.clear_task_list()
        self.projectLabel.setText(TodoService.selected_project.replace("/", " > "))
        if TodoService.todo:
            for task in TodoService.todo.filter(FilterProjects(TodoService.selected_project)):
                if not task.hidden:
                    self.add_task(task)

    def clear_task_list(self) -> None:
        """
        Reset the task list and clear all current tasks.
        """
        layout = self.tasksContainer.layout()
        for i in range(layout.count(), -1, -1):
            item = layout.takeAt(i)
            if item and item.widget():
                item.widget().deleteLater()

    def add_task(self, task: Task) -> None:
        """
        Add a task to the task list.

        :param task: The task to add to the task list.
        :type task: Task
        """
        task_widget = TaskWidget(task)
        task_widget.setMinimumHeight(120)
        self.tasksContainer.layout().addWidget(task_widget)

        # Add click functionality
        task_widget.taskButton.clicked.connect(lambda: self.update_details(task))
    
    def on_project_changed(self, current: QModelIndex, previous: QModelIndex) -> None:
        """
        A hook function for when the project is changed from the left sidebar project tree. This updates the selected project.

        :param current: The selected project in the tree.
        :type current: QModelIndex
        :param previous: The previously selected object in the tree.
        :type previous: QModelIndex
        """
        parent: str = current.parent().siblingAtColumn(0).data()
        if parent:
            # Clicked on a child
            child: str = current.siblingAtColumn(0).data()
            TodoService.selected_project = parent + "/" + child
        else:
            TodoService.selected_project = current.siblingAtColumn(0).data()

        self.update_task_list()

    def update_details(self, task: Task) -> None:
        """
        Update task details in the GUI.

        :param task: The task to update details for.
        :type task: Task
        """
        TodoService.selected_task = task
        self.descriptionEdit.setText(task.desc)
        self.detailsTextEdit.setPlainText(task.details)
        
        self.creationDateEdit.setDate(QDate(*list(
            map(int, task.creation_date.split("-")
        ))) if task.creation_date else QDate(2000, 1, 1))
        self.thresholdDateEdit.setDate(QDate(*list(
            map(int, task.threshold.split("-")
        ))) if task.threshold else QDate(2000, 1, 1))
        self.scheduledDateEdit.setDate(QDate(*list(
            map(int, task.scheduled.split("-")
        ))) if task.scheduled else QDate(2000, 1, 1))
        self.dueDateEdit.setDate(QDate(*list(
            map(int, task.due.split("-")
        ))) if task.due else QDate(2000, 1, 1))
        self.completionDateEdit.setDate(QDate(*list(
            map(int, task.completion_date.split("-")
        ))) if task.completion_date else QDate(2000, 1, 1))

        self.priorityComboBox.setCurrentText(task.priority.name if task.priority else "None")

        self.projectsLineEdit.setText(" ".join(task.projects))
        self.contextsLineEdit.setText(" ".join(task.contexts))

        self.lengthLineEdit.setText(str(task.length))
        self.difficultyLineEdit.setText(str(task.difficulty))
        self.lengthLineEdit.setText(",".join(task.links) if task.links else "")

        self.hiddenCheckBox.setCheckState(Qt.CheckState.Checked if task.hidden else Qt.CheckState.Unchecked)
    
    def update_todo(self, property: str, value: Any) -> None:
        """
        Modify the todo.txt file with the selected task and update its UI.

        :param property: The attribute of the selected task to modify.
        :type property: str
        :param value: The value for the attribute to be set to.
        :type value: Any
        """
        task = TodoService.selected_task

        task_index: int = TodoService.todo.tasks.index(task)
        if task_index >= 0 and hasattr(TodoService.todo.tasks[task_index], property):
            setattr(TodoService.todo.tasks[task_index], property, value)
        # TODO - make saving automatic
        TodoService.todo.save()

        layout = self.tasksContainer.layout()
        for i in range(layout.count()):
            item = layout.itemAt(i)
            widget = item.widget()

            if isinstance(widget, TaskWidget):
                widget.update_ui()
        
        self.update_planner()
    
    def update_planner(self) -> None:
        """
        Update the UI of the planner.
        """
        self.clear_planner()
        planner = PlannerService.generate_planner(TodoService.todo)

        for day, tasks in planner.items():
            day_widget = DayWidget()
            day_widget.dayLabel.setText(day.strftime("%A, %B %d"))
            day_widget.setMinimumWidth(600)
            self.plannerLayout.layout().addWidget(day_widget)
            
            for plan in tasks:
                for task in TodoService.todo.tasks:
                    if task.desc == plan.desc and task.projects == plan.projects and task.creation_date == plan.creation_date and task.difficulty == plan.difficulty and task.threshold == plan.threshold and task.due == plan.due and task.priority == plan.priority and task.contexts == plan.contexts:
                        task.scheduled = plan.scheduled
                        day_widget.add_task(task)
        
        sel: Task | None = TodoService.selected_task
        if sel == None:
            TodoService.selected_task = TodoService.todo.tasks[0]
            return
        for task in TodoService.todo.tasks:
            if task.desc == sel.desc and task.projects == sel.projects and task.creation_date == sel.creation_date and task.difficulty == sel.difficulty and task.threshold == sel.threshold and task.due == sel.due and task.priority == sel.priority and task.contexts == sel.contexts:
                TodoService.selected_task = task
    
    def clear_planner(self) -> None:
        """
        Clear the content of the planner.
        """
        layout = self.plannerLayout.layout()
        for i in range(layout.count(), -1, -1):
            item = layout.takeAt(i)
            if item and item.widget():
                item.widget().deleteLater()