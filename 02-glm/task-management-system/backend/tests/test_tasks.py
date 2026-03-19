import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base, get_db
from app.main import app


SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

app.dependency_overrides[get_db] = get_db

client = TestClient(app)


@pytest.fixture(scope="module")
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def auth_token(setup_db):
    client.post(
        "/api/users/register",
        json={
            "username": "taskuser",
            "email": "task@example.com",
            "password": "test123"
        }
    )
    response = client.post(
        "/api/users/login",
        data={
            "username": "taskuser",
            "password": "test123"
        }
    )
    return response.json()["access_token"]


def test_create_task(auth_token):
    response = client.post(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "title": "测试任务",
            "description": "这是一个测试任务",
            "status": "pending",
            "priority": "high"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "测试任务"
    assert data["status"] == "pending"


def test_get_tasks(auth_token):
    client.post(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "title": "任务1",
            "description": "描述1"
        }
    )
    
    response = client.get(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_get_task_by_id(auth_token):
    create_response = client.post(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "title": "任务详情测试",
            "description": "描述"
        }
    )
    task_id = create_response.json()["id"]
    
    response = client.get(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "任务详情测试"


def test_update_task(auth_token):
    create_response = client.post(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "title": "待更新任务",
            "description": "描述"
        }
    )
    task_id = create_response.json()["id"]
    
    response = client.put(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "title": "已更新任务",
            "status": "completed"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "已更新任务"
    assert data["status"] == "completed"


def test_delete_task(auth_token):
    create_response = client.post(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "title": "待删除任务",
            "description": "描述"
        }
    )
    task_id = create_response.json()["id"]
    
    response = client.delete(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 204
    
    get_response = client.get(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert get_response.status_code == 404
