import pytest
from httpx import AsyncClient
from fastapi import status
from app.main import app

@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "healthy"}

@pytest.mark.asyncio
async def test_root():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == status.HTTP_200_OK
        assert "message" in response.json()

@pytest.mark.asyncio
async def test_user_registration():
    async with AsyncClient(app=app, base_url="http://test") as client:
        unique_username = f"testuser_{pytest.helpers.unique_id()}"
        unique_email = f"test_{pytest.helpers.unique_id()}@example.com"
        
        response = await client.post(
            "/api/v1/auth/register",
            json={
                "username": unique_username,
                "email": unique_email,
                "password": "testpassword123"
            }
        )
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["username"] == unique_username
        assert data["email"] == unique_email
        assert "id" in data
        assert "hashed_password" not in data

@pytest.mark.asyncio
async def test_user_registration_duplicate_username():
    async with AsyncClient(app=app, base_url="http://test") as client:
        unique_email = f"test_{pytest.helpers.unique_id()}@example.com"
        
        response = await client.post(
            "/api/v1/auth/register",
            json={
                "username": "duplicateuser",
                "email": unique_email,
                "password": "testpassword123"
            }
        )
        assert response.status_code == status.HTTP_200_OK
        
        response2 = await client.post(
            "/api/v1/auth/register",
            json={
                "username": "duplicateuser",
                "email": f"another_{pytest.helpers.unique_id()}@example.com",
                "password": "testpassword123"
            }
        )
        assert response2.status_code == status.HTTP_400_BAD_REQUEST

@pytest.mark.asyncio
async def test_user_login():
    async with AsyncClient(app=app, base_url="http://test") as client:
        unique_username = f"loginuser_{pytest.helpers.unique_id()}"
        unique_email = f"login_{pytest.helpers.unique_id()}@example.com"
        
        await client.post(
            "/api/v1/auth/register",
            json={
                "username": unique_username,
                "email": unique_email,
                "password": "loginpassword123"
            }
        )
        
        response = await client.post(
            "/api/v1/auth/login",
            json={
                "username": unique_username,
                "password": "loginpassword123"
            }
        )
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "user" in data

@pytest.mark.asyncio
async def test_user_login_wrong_password():
    async with AsyncClient(app=app, base_url="http://test") as client:
        unique_username = f"wronguser_{pytest.helpers.unique_id()}"
        unique_email = f"wrong_{pytest.helpers.unique_id()}@example.com"
        
        await client.post(
            "/api/v1/auth/register",
            json={
                "username": unique_username,
                "email": unique_email,
                "password": "correctpassword"
            }
        )
        
        response = await client.post(
            "/api/v1/auth/login",
            json={
                "username": unique_username,
                "password": "wrongpassword"
            }
        )
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

@pytest.mark.asyncio
async def test_get_current_user_unauthorized():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/api/v1/users/me")
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

@pytest.mark.asyncio
async def test_task_crud_operations():
    async with AsyncClient(app=app, base_url="http://test") as client:
        unique_username = f"taskuser_{pytest.helpers.unique_id()}"
        unique_email = f"task_{pytest.helpers.unique_id()}@example.com"
        
        await client.post(
            "/api/v1/auth/register",
            json={
                "username": unique_username,
                "email": unique_email,
                "password": "taskpassword123"
            }
        )
        
        login_response = await client.post(
            "/api/v1/auth/login",
            json={
                "username": unique_username,
                "password": "taskpassword123"
            }
        )
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        create_response = await client.post(
            "/api/v1/tasks/",
            json={
                "title": "Test Task",
                "description": "This is a test task",
                "status": "pending",
                "priority": "medium"
            },
            headers=headers
        )
        assert create_response.status_code == status.HTTP_201_CREATED
        task_data = create_response.json()
        assert task_data["title"] == "Test Task"
        task_id = task_data["id"]
        
        get_response = await client.get(
            f"/api/v1/tasks/{task_id}",
            headers=headers
        )
        assert get_response.status_code == status.HTTP_200_OK
        assert get_response.json()["title"] == "Test Task"
        
        list_response = await client.get(
            "/api/v1/tasks/",
            headers=headers
        )
        assert list_response.status_code == status.HTTP_200_OK
        assert len(list_response.json()) >= 1
        
        update_response = await client.put(
            f"/api/v1/tasks/{task_id}",
            json={
                "title": "Updated Test Task",
                "status": "in_progress"
            },
            headers=headers
        )
        assert update_response.status_code == status.HTTP_200_OK
        assert update_response.json()["title"] == "Updated Test Task"
        assert update_response.json()["status"] == "in_progress"
        
        delete_response = await client.delete(
            f"/api/v1/tasks/{task_id}",
            headers=headers
        )
        assert delete_response.status_code == status.HTTP_200_OK
        
        get_deleted_response = await client.get(
            f"/api/v1/tasks/{task_id}",
            headers=headers
        )
        assert get_deleted_response.status_code == status.HTTP_404_NOT_FOUND

@pytest.mark.asyncio
async def test_task_filtering():
    async with AsyncClient(app=app, base_url="http://test") as client:
        unique_username = f"filteruser_{pytest.helpers.unique_id()}"
        unique_email = f"filter_{pytest.helpers.unique_id()}@example.com"
        
        await client.post(
            "/api/v1/auth/register",
            json={
                "username": unique_username,
                "email": unique_email,
                "password": "filterpassword123"
            }
        )
        
        login_response = await client.post(
            "/api/v1/auth/login",
            json={
                "username": unique_username,
                "password": "filterpassword123"
            }
        )
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        await client.post(
            "/api/v1/tasks/",
            json={
                "title": "High Priority Task",
                "description": "Important task",
                "status": "pending",
                "priority": "high"
            },
            headers=headers
        )
        
        await client.post(
            "/api/v1/tasks/",
            json={
                "title": "Completed Task",
                "description": "Already done",
                "status": "completed",
                "priority": "medium"
            },
            headers=headers
        )
        
        filtered_response = await client.get(
            "/api/v1/tasks/?status=completed",
            headers=headers
        )
        assert filtered_response.status_code == status.HTTP_200_OK
        for task in filtered_response.json():
            assert task["status"] == "completed"
        
        priority_response = await client.get(
            "/api/v1/tasks/?priority=high",
            headers=headers
        )
        assert priority_response.status_code == status.HTTP_200_OK
        for task in priority_response.json():
            assert task["priority"] == "high"
        
        search_response = await client.get(
            "/api/v1/tasks/?keyword=Priority",
            headers=headers
        )
        assert search_response.status_code == status.HTTP_200_OK
        for task in search_response.json():
            assert "Priority" in task["title"] or "Priority" in (task["description"] or "")
