from datetime import datetime
from typing import Dict, Any


class Task:
    """
    Represents a single todo item with properties: id, title, description, completed, created_at.
    """
    
    # Class variable to track the next available ID
    _next_id = 1

    def __init__(self, title: str, description: str = ""):
        """
        Initialize a new task with auto-generated ID, current timestamp, and default completion status.
        
        Args:
            title (str): The task title
            description (str, optional): The task description. Defaults to "".
        """
        self.id = Task._next_id
        Task._next_id += 1
        self.title = title
        self.description = description
        self.completed = False  # Default to False
        self.created_at = datetime.now()  # Set to current time

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the task to a dictionary representation.
        
        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """
        Create a Task instance from a dictionary representation.
        
        Args:
            data (Dict[str, Any]): Dictionary representation of a task
            
        Returns:
            Task: Task instance
        """
        task = cls(data["title"], data["description"])
        task.id = data["id"]
        task.completed = data["completed"]
        # Update the next_id if necessary to avoid conflicts
        if task.id >= Task._next_id:
            Task._next_id = task.id + 1
        return task