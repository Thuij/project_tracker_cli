# Python Project Management CLI Tool

## Project Description

This is a Python-based Command-Line Interface application
designed to manage users, projects, and tasks.

The application allows administrators to create users,
assign projects, create tasks, assign contributors,
complete tasks, and edit project information.

Data is stored locally using JSON file persistence.

## Features

1. Create and list users.
2. Create projects for specific users.
3. Display projects belonging to specific users.
4. Add tasks to projects.
5. Mark tasks as completed.
6. Assign multiple contributors to tasks.
7. Edit project details.
8. Edit task details.
9. Save and retrieve information using JSON.
10. Handle errors and invalid input.

## Technologies Used

- Python 3.10+
- Object-Oriented Programming
- argparse
- JSON
- Rich
- pytest
- Git and GitHub

## Installation

Clone the repository:

    git clone https://github.com/YOUR-USERNAME/project-tracker-cli.git

Navigate into the project:

    cd project-tracker-cli

Install dependencies:

    pip install -r requirements.txt

## Running the Application

Create a user:

    python main.py add-user --name "Alex"

List users:

    python main.py list-users

Create a project:

    python main.py add-project --user 1 --title "CLI Tool"

List projects:

    python main.py list-projects

Display projects for one user:

    python main.py list-projects --user 1

Create a task:

    python main.py add-task --project 1 --title "Implement add-task"

Assign a contributor:

    python main.py assign-contributor --project 1 --task 1 --user 1

Complete a task:

    python main.py complete-task --project 1 --task 1

Edit a project:

    python main.py edit-project --project 1 --title "Updated CLI Tool"

Edit a task:

    python main.py edit-task --project 1 --task 1 --title "Updated Task"

## Running Tests

Run:

    python -m pytest -v

## Data Relationships

User to Project:
One user can own multiple projects.

Project to Task:
One project can contain multiple tasks.

Task to Contributors:
One task can have multiple contributors.
A user can contribute to multiple tasks.

## Data Persistence

The application automatically saves records in:

    data/tracker.json

The JSON file is created automatically when
the first record is saved.

## Project Structure

project_tracker_cli/
    main.py
    README.md
    requirements.txt
    Pipfile
    project_tracker/
        __init__.py
        models.py
        manager.py
        storage.py
        cli.py
    tests/
        test_manager.py
    data/

## Author

Python Project Management CLI Lab

## License

This project is created for educational purposes.