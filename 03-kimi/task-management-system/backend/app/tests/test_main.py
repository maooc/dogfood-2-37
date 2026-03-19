import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.db.session import Base, get_db
from app.core.security import get_password_hash
from app.models.user import User
from app.models.task import Task, TaskStatus, TaskPriority

# 创建测试数据库
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function")
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def test_user(client):
    """创建测试用户"""
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword123",
        "full_name": "Test User"
    }
    response = client.post("/api/v1/auth/register", json=user_data)
    assert response.status_code == 201
    return user_data


@pytest.fixture(scope="function")
def auth_token(client, test_user):
    """获取认证令牌"""
    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": test_user["username"],
            "password": test_user["password"]
        }
    )
    assert response.status_code == 200
    return response.json()["access_token"]


class TestAuth:
    """认证相关测试"""
    
    def test_register_user(self, client):
        """测试用户注册"""
        response = client.post("/api/v1/auth/register", json={
            "email": "new@example.com",
            "username": "newuser",
            "password": "newpassword123"
        })
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "new@example.com"
        assert data["username"] == "newuser"
        assert "id" in data
    
    def test_register_duplicate_email(self, client, test_user):
        """测试重复邮箱注册"""
        response = client.post("/api/v1/auth/register", json={
            "email": test_user["email"],
            "username": "anotheruser",
            "password": "password123"
        })
        assert response.status_code == 400
        assert "邮箱" in response.json()["detail"]
    
    def test_login_success(self, client, test_user):
        """测试登录成功"""
        response = client.post("/api/v1/auth/login", data={
            "username": test_user["username"],
            "password": test_user["password"]
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
    
    def test_login_failure(self, client):
        """测试登录失败"""
        response = client.post("/api/v1/auth/login", data={
            "username": "nonexistent",
            "password": "wrongpassword"
        })
        assert response.status_code == 401


class TestUsers:
    """用户相关测试"""
    
    def test_get_current_user(self, client, auth_token):
        """测试获取当前用户信息"""
        response = client.get(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "testuser"
    
    def test_update_user(self, client, auth_token):
        """测试更新用户信息"""
        response = client.put(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"full_name": "Updated Name"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["full_name"] == "Updated Name"


class TestTasks:
    """任务相关测试"""
    
    def test_create_task(self, client, auth_token):
        """测试创建任务"""
        response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={
                "title": "Test Task",
                "description": "Test Description",
                "status": "todo",
                "priority": "high"
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Task"
        assert data["status"] == "todo"
    
    def test_get_tasks(self, client, auth_token):
        """测试获取任务列表"""
        # 先创建一个任务
        client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Task 1", "status": "todo"}
        )
        
        response = client.get(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1
    
    def test_get_task_detail(self, client, auth_token):
        """测试获取任务详情"""
        # 创建任务
        create_response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Detail Task"}
        )
        task_id = create_response.json()["id"]
        
        # 获取详情
        response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Detail Task"
    
    def test_update_task(self, client, auth_token):
        """测试更新任务"""
        # 创建任务
        create_response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Original Title"}
        )
        task_id = create_response.json()["id"]
        
        # 更新任务
        response = client.put(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Updated Title", "status": "in_progress"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["status"] == "in_progress"
    
    def test_delete_task(self, client, auth_token):
        """测试删除任务"""
        # 创建任务
        create_response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Task to Delete"}
        )
        task_id = create_response.json()["id"]
        
        # 删除任务
        response = client.delete(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 204
        
        # 确认已删除
        get_response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert get_response.status_code == 404
    
    def test_filter_tasks(self, client, auth_token):
        """测试任务筛选"""
        # 创建不同状态的任务
        client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Todo Task", "status": "todo"}
        )
        client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"title": "Completed Task", "status": "completed"}
        )
        
        # 按状态筛选
        response = client.get(
            "/api/v1/tasks?status=completed",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert all(task["status"] == "completed" for task in data)


class TestHealth:
    """健康检查测试"""
    
    def test_health_check(self, client):
        """测试健康检查端点"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_root(self, client):
        """测试根路由"""
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()
