# Todo App

A console-based todo application with enhanced task model features including auto-generated unique IDs, creation timestamps, and default completion status.

## Features

- Add, list, update, and delete tasks
- Auto-generated unique incremental IDs starting from 1
- Automatic creation timestamp for each task
- Default completed status set to False for new tasks
- Mark tasks as complete/incomplete

## Prerequisites

- Python 3.13+
- UV package manager

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Run the application:
   ```bash
   uv run todo-app
   ```

## Usage

The application provides a console interface for managing your tasks. You can:

- Add new tasks with titles and descriptions
- List all tasks with their status and creation time
- Update task details
- Mark tasks as complete or incomplete
- Delete tasks

## Architecture

The application follows a clean architecture with separation of concerns:

- `models/` - Contains the Task model with enhanced features
- `services/` - Business logic for task management
- `cli/` - Console interface for user interaction
- `storage/` - In-memory storage implementation

## Testing

Run the tests using pytest:

```bash
# Run all tests
pytest

# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/
```