from .models import User, Project, Task


class ProjectManager:

    def __init__(self, storage):
        self.storage = storage
        self.users = []
        self.projects = []
        self.load_data()

    def load_data(self):
        data = self.storage.load()

        self.users = [
            User.from_dict(user)
            for user in data["users"]
        ]

        self.projects = [
            Project.from_dict(project)
            for project in data["projects"]
        ]

    def save_data(self):
        data = {
            "users": [
                user.to_dict() for user in self.users
            ],
            "projects": [
                project.to_dict() for project in self.projects
            ]
        }

        self.storage.save(data)

    def next_user_id(self):
        return max(
            (user.id for user in self.users),
            default=0
        ) + 1

    def next_project_id(self):
        return max(
            (project.id for project in self.projects),
            default=0
        ) + 1

    def next_task_id(self):
        tasks = [
            task
            for project in self.projects
            for task in project.tasks
        ]

        return max(
            (task.id for task in tasks),
            default=0
        ) + 1

    def get_user(self, user_id):
        for user in self.users:
            if user.id == user_id:
                return user

        raise ValueError("User not found.")

    def get_project(self, project_id):
        for project in self.projects:
            if project.id == project_id:
                return project

        raise ValueError("Project not found.")

    def get_task(self, project, task_id):
        for task in project.tasks:
            if task.id == task_id:
                return task

        raise ValueError("Task not found.")

    def add_user(self, name, email=""):
        if not name.strip():
            raise ValueError("Name cannot be empty.")

        for user in self.users:
            if user.name.lower() == name.strip().lower():
                raise ValueError("User already exists.")

        user = User(
            self.next_user_id(),
            name.strip(),
            email.strip()
        )

        self.users.append(user)
        self.save_data()

        return user

    def list_users(self):
        return self.users

    def add_project(self, user_id, title, description=""):
        self.get_user(user_id)

        if not title.strip():
            raise ValueError("Project title cannot be empty.")

        project = Project(
            self.next_project_id(),
            title.strip(),
            user_id,
            description.strip()
        )

        self.projects.append(project)
        self.save_data()

        return project

    def list_projects(self, user_id=None):
        if user_id is not None:
            self.get_user(user_id)

        return [
            project for project in self.projects
            if user_id is None or project.owner_id == user_id
        ]

    def add_task(self, project_id, title, description=""):
        project = self.get_project(project_id)

        if not title.strip():
            raise ValueError("Task title cannot be empty.")

        task = Task(
            self.next_task_id(),
            title.strip(),
            description.strip()
        )

        project.tasks.append(task)
        self.save_data()

        return task

    def assign_contributor(self, project_id, task_id, user_id):
        self.get_user(user_id)

        project = self.get_project(project_id)
        task = self.get_task(project, task_id)

        if user_id not in task.contributor_ids:
            task.contributor_ids.append(user_id)

        self.save_data()

        return task

    def complete_task(self, project_id, task_id):
        project = self.get_project(project_id)
        task = self.get_task(project, task_id)

        task.completed = True

        self.save_data()

        return task

    def edit_project(self, project_id, title=None, description=None):
        project = self.get_project(project_id)

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")

            project.title = title.strip()

        if description is not None:
            project.description = description.strip()

        self.save_data()

        return project

    def edit_task(self, project_id, task_id, title=None, description=None):
        project = self.get_project(project_id)
        task = self.get_task(project, task_id)

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")

            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        self.save_data()

        return task
