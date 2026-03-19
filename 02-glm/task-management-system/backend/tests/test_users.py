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


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = get_db

client = TestClient(app)


@pytest.fixture(scope="module")
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_register_user(setup_db):
    response = client.post(
        "/api/users/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "test123"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"


def test_register_duplicate_username(setup_db):
    client.post(
        "/api/users/register",
        json={
            "username": "testuser2",
            "email": "test2@example.com",
            "password": "test123"
        }
    )
    response = client.post(
        "/api/users/register",
        json={
            "username": "testuser2",
            "email": "test3@example.com",
            "password": "test123"
        }
    )
    assert response.status_code == 400


def test_login_user(setup_db):
    client.post(
        "/api/users/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "test123"
        }
    )
    response = client.post(
        "/api/users/login",
        data={
            "username": "loginuser",
            "password": "test123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_credentials(setup_db):
    response = client.post(
        "/api/users/login",
        data={
            "username": "nonexistent",
            "password": "wrongpass"
        }
    )
    assert response.status_code == 401
