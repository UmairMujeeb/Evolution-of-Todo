from todo_app.services.task_service import TaskService
from todo_app.cli.interface import CLIInterface


def main():
    """
    Main entry point for the todo application.
    """
    # Initialize the task service and CLI interface
    task_service = TaskService()
    cli_interface = CLIInterface(task_service)

    # Run the CLI interface
    cli_interface.run()


# API Endpoints for web integration
def create_task_api(task_service: TaskService, title: str, description: str = ""):
    """
    API endpoint to create a new task with auto-generated ID and timestamp.

    Args:
        task_service (TaskService): The task service to use
        title (str): The task title
        description (str, optional): The task description. Defaults to "".

    Returns:
        dict: Dictionary representation of the created task
    """
    task = task_service.add_task(title, description)
    return task.to_dict()


def get_task_api(task_service: TaskService, task_id: int):
    """
    API endpoint to get a task by its ID.

    Args:
        task_service (TaskService): The task service to use
        task_id (int): The task ID

    Returns:
        dict or None: Dictionary representation of the task if found, None otherwise
    """
    task = task_service.get_task(task_id)
    return task.to_dict() if task else None


def update_task_api(task_service: TaskService, task_id: int, title: str = None, description: str = None):
    """
    API endpoint to update a task.

    Args:
        task_service (TaskService): The task service to use
        task_id (int): The task ID
        title (str, optional): New title if provided
        description (str, optional): New description if provided

    Returns:
        dict or None: Dictionary representation of the updated task if found, None otherwise
    """
    task = task_service.update_task(task_id, title, description)
    return task.to_dict() if task else None


def delete_task_api(task_service: TaskService, task_id: int):
    """
    API endpoint to delete a task.

    Args:
        task_service (TaskService): The task service to use
        task_id (int): The task ID

    Returns:
        bool: True if task was deleted, False if not found
    """
    return task_service.delete_task(task_id)


def mark_task_complete_api(task_service: TaskService, task_id: int):
    """
    API endpoint to mark a task as complete.

    Args:
        task_service (TaskService): The task service to use
        task_id (int): The task ID

    Returns:
        dict or None: Dictionary representation of the updated task if found, None otherwise
    """
    task = task_service.mark_task_complete(task_id)
    return task.to_dict() if task else None


def mark_task_incomplete_api(task_service: TaskService, task_id: int):
    """
    API endpoint to mark a task as incomplete.

    Args:
        task_service (TaskService): The task service to use
        task_id (int): The task ID

    Returns:
        dict or None: Dictionary representation of the updated task if found, None otherwise
    """
    task = task_service.mark_task_incomplete(task_id)
    return task.to_dict() if task else None


def list_tasks_api(task_service: TaskService):
    """
    API endpoint to list all tasks.

    Args:
        task_service (TaskService): The task service to use

    Returns:
        list: List of dictionary representations of all tasks
    """
    tasks = task_service.list_tasks()
    return [task.to_dict() for task in tasks]


if __name__ == "__main__":
    main()