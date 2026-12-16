import argparse
from rich.console import Console
from rich.table import Table

from .manager import ProjectManager
from .storage import JSONStorage


console = Console()


def build_parser():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI"
    )

    parser.add_argument(
        "--data",
        default="data/tracker.json",
        help="Path to the JSON data file"
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user
    p = commands.add_parser("add-user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", default="")

    # List users
    commands.add_parser("list-users")

    # Add project
    p = commands.add_parser("add-project")
    p.add_argument("--user", type=int, required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")

    # List projects
    p = commands.add_parser("list-projects")
    p.add_argument("--user", type=int)

    # Add task
    p = commands.add_parser("add-task")
    p.add_argument("--project", type=int, required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")

    # Complete task
    p = commands.add_parser("complete-task")
    p.add_argument("--project", type=int, required=True)
    p.add_argument("--task", type=int, required=True)

    # Assign contributor
    p = commands.add_parser("assign-contributor")
    p.add_argument("--project", type=int, required=True)
    p.add_argument("--task", type=int, required=True)
    p.add_argument("--user", type=int, required=True)

    # Edit project
    p = commands.add_parser("edit-project")
    p.add_argument("--project", type=int, required=True)
    p.add_argument("--title")
    p.add_argument("--description")

    # Edit task
    p = commands.add_parser("edit-task")
    p.add_argument("--project", type=int, required=True)
    p.add_argument("--task", type=int, required=True)
    p.add_argument("--title")
    p.add_argument("--description")

    return parser


def display_users(manager):
    table = Table("ID", "Name", "Email")

    for user in manager.list_users():
        table.add_row(
            str(user.id),
            user.name,
            user.email or "-"
        )

    console.print(table)


def display_projects(manager, user_id=None):
    projects = manager.list_projects(user_id)

    table = Table(
        "Project ID",
        "Title",
        "Owner ID",
        "Number of Tasks"
    )

    for project in projects:
        table.add_row(
            str(project.id),
            project.title,
            str(project.owner_id),
            str(len(project.tasks))
        )

        for task in project.tasks:
            status = (
                "[green]Completed[/green]"
                if task.completed
                else "[yellow]Pending[/yellow]"
            )

            console.print(
                f"Task #{task.id}: {task.title} - {status}"
            )

            console.print(
                f"Contributors: {task.contributor_ids}"
            )

    console.print(table)


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        storage = JSONStorage(args.data)
        manager = ProjectManager(storage)

        if args.command == "add-user":
            user = manager.add_user(
                args.name,
                args.email
            )

            console.print(
                f"[green]User created successfully! ID: {user.id}[/green]"
            )

        elif args.command == "list-users":
            display_users(manager)

        elif args.command == "add-project":
            project = manager.add_project(
                args.user,
                args.title,
                args.description
            )

            console.print(
                f"[green]Project created! ID: {project.id}[/green]"
            )

        elif args.command == "list-projects":
            display_projects(manager, args.user)

        elif args.command == "add-task":
            task = manager.add_task(
                args.project,
                args.title,
                args.description
            )

            console.print(
                f"[green]Task created! ID: {task.id}[/green]"
            )

        elif args.command == "complete-task":
            task = manager.complete_task(
                args.project,
                args.task
            )

            console.print(
                f"[green]Task {task.id} completed![/green]"
            )

        elif args.command == "assign-contributor":
            manager.assign_contributor(
                args.project,
                args.task,
                args.user
            )

            console.print(
                "[green]Contributor assigned successfully![/green]"
            )

        elif args.command == "edit-project":
            project = manager.edit_project(
                args.project,
                args.title,
                args.description
            )

            console.print(
                f"[green]Project {project.id} updated![/green]"
            )

        elif args.command == "edit-task":
            task = manager.edit_task(
                args.project,
                args.task,
                args.title,
                args.description
            )

            console.print(
                f"[green]Task {task.id} updated![/green]"
            )

        return 0

    except (ValueError, OSError) as error:
        console.print(f"[red]Error: {error}[/red]")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
