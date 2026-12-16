
from dataclasses import dataclass, field


@dataclass
class User:
    id: int
    name: str
    email: str = ""

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=int(data["id"]),
            name=data["name"],
            email=data.get("email", "")
        )


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
    contributor_ids: list = field(default_factory=list)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "contributor_ids": self.contributor_ids
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=int(data["id"]),
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            contributor_ids=data.get("contributor_ids", [])
        )


@dataclass
class Project:
    id: int
    title: str
    owner_id: int
    description: str = ""
    tasks: list = field(default_factory=list)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "owner_id": self.owner_id,
            "description": self.description,
            "tasks": [
                task.to_dict() for task in self.tasks
            ]
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=int(data["id"]),
            title=data["title"],
            owner_id=int(data["owner_id"]),
            description=data.get("description", ""),
            tasks=[
                Task.from_dict(task)
                for task in data.get("tasks", [])
            ]
        )
