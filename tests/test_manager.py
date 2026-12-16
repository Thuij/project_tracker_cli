import pytest
from project_tracker.manager import ProjectManager
from project_tracker.storage import JSONStorage


@pytest.fixture
def manager(tmp_path):
    data_file = tmp_path / "test_data.json"
    storage = JSONStorage(data_file)
    return ProjectManager(storage)


def test_add_user(manager):
    user = manager.add_user("Alex")
    assert user.name == "Alex"


def test_duplicate_user(manager):
    manager.add_user("Alex")

    with pytest.raises(ValueError):
        manager.add_user("Alex")


def test_add_project(manager):
    user = manager.add_user("Alex")
    project = manager.add_project(user.id, "CLI Tool")

    assert project.title == "CLI Tool"
    assert project.owner_id == user.id


def test_add_task(manager):
    user = manager.add_user("Alex")
    project = manager.add_project(user.id, "CLI Tool")
    task = manager.add_task(project.id, "Build CLI")

    assert task.title == "Build CLI"


def test_complete_task(manager):
    user = manager.add_user("Alex")
    project = manager.add_project(user.id, "CLI Tool")
    task = manager.add_task(project.id, "Build CLI")

    manager.complete_task(project.id, task.id)

    assert task.completed is True
