from typing import Dict, List, Optional
from todo_app.models.task import Task


class TaskService:
    """
    Service class to manage tasks with business logic.
    """
    
    def __init__(self):
        """
        Initialize the TaskService with an empty in-memory storage.
        """
        self._tasks: Dict[int, Task] = {}

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with auto-generated ID and timestamp.
        
        Args:
            title (str): The task title
            description (str, optional): The task description. Defaults to "".
            
        Returns:
            Task: The created task
        """
        task = Task(title, description)
        self._tasks[task.id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def list_tasks(self) -> List[Task]:
        """
        List all tasks.
        
        Returns:
            List[Task]: List of all tasks
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """
        Update a task's title and/or description.
        
        Args:
            task_id (int): The task ID
            title (str, optional): New title if provided
            description (str, optional): New description if provided
            
        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            bool: True if task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task:
            task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task:
            task.completed = False
        return task