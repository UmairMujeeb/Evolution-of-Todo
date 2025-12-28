from typing import Any


class TaskValidationError(Exception):
    """
    Exception raised when a task validation fails.
    """
    pass


class TaskNotFoundError(Exception):
    """
    Exception raised when a task is not found.
    """
    pass


def validate_task_data(title: str, description: str = "") -> None:
    """
    Validate task data before creating or updating a task.
    
    Args:
        title (str): The task title
        description (str, optional): The task description. Defaults to "".
        
    Raises:
        TaskValidationError: If validation fails
    """
    if not title or not title.strip():
        raise TaskValidationError("Task title cannot be empty or just whitespace")
    
    if len(title) > 255:
        raise TaskValidationError("Task title cannot exceed 255 characters")
    
    if description and len(description) > 1000:
        raise TaskValidationError("Task description cannot exceed 1000 characters")


def validate_task_id(task_id: Any) -> int:
    """
    Validate that a task ID is a positive integer.
    
    Args:
        task_id (Any): The task ID to validate
        
    Returns:
        int: The validated task ID
        
    Raises:
        TaskValidationError: If validation fails
    """
    if not isinstance(task_id, int) or task_id <= 0:
        raise TaskValidationError(f"Task ID must be a positive integer, got {task_id}")
    
    return task_id