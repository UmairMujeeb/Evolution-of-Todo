# QWEN.md - Instructions for using Qwen

This file contains instructions and context for the Qwen AI assistant when working on this project.

## Project Context

This is a console-based todo application built with Python 3.13+. The application stores tasks in-memory using a list of dictionaries and provides core task management functionality.

## Key Features

- Auto-generated unique incremental IDs starting from 1
- Automatic creation timestamp for each task using ISO 8601 format
- Default completed status set to False for new tasks
- Ability to mark tasks as complete/incomplete

## Architecture

- `src/todo_app/models/task.py` - Enhanced Task model with ID generation, timestamp, and status
- `src/todo_app/services/task_service.py` - Business logic for task operations
- `src/todo_app/cli/interface.py` - Console interface for user interaction
- `src/todo_app/storage/` - In-memory storage implementation
- `tests/` - Unit and integration tests

## Development Guidelines

- Follow the test-first approach (TDD)
- Maintain clean code practices
- Follow Python PEP 8 guidelines
- Ensure all code is generated from specifications
- Keep dependencies minimal

## Technology Stack

- Python 3.13+
- UV for dependency management
- pytest for testing
- In-memory storage using list of dictionaries
- Spec-Kit Plus for project structure