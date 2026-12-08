import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db
from app import models
from app.database import Base
from app.config import settings
from alembic import command
from app.oauth2 import create_access_token

SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}_test"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

TestingSessionLocal = sessionmaker(bind=engine, autoflush=False)


@pytest.fixture()
def session():
    Base.metadata.drop_all(bind=engine) 
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
    
    

@pytest.fixture()
def client(session):
    def override_get_db():
        try:
            yield session
        finally:
            session.close()
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)

@pytest.fixture
def test_user(client):
    user_data = {'email': 'ayaan123@gmail.com', 'password': 'ayaan123'}
    res = client.post("/users/", json = user_data)
    assert res.status_code == 201
    print(res.json())
    new_user = res.json()
    new_user['password'] = user_data['password']
    return new_user

@pytest.fixture
def test_user2(client):
    user_data = {'email': 'ayaanali@gmail.com', 'password': 'ayaan123'}
    res = client.post("/users/", json = user_data)
    assert res.status_code == 201
    print(res.json())
    new_user = res.json()
    new_user['password'] = user_data['password']
    return new_user

@pytest.fixture
def token(test_user):
    return create_access_token({"user_id": test_user['id']})

@pytest.fixture
def authorized_client(client, token):
    client.headers = {
        **client.headers,
        "Authorization": f"Bearer {token}"
    }

    return client

@pytest.fixture
def test_post(test_user, session, test_user2):
    post_data = [
        {
        "title": "avengers",
        "content": "cap",
        "owner_id": test_user['id']
    },
        
        {
        "title": "lol",
        "content": "lpplpl",
        "owner_id": test_user['id']
    },
        {
        "title": "MY N AME IOS",
        "content": "my  name isaya",
        "owner_id": test_user2['id']
        
    }
    ]

    def create_post_model(post):
        return models.Post(**post)

    post_map = map(create_post_model, post_data)
    post = list(post_map)

    session.add_all(post)
    # session.add_all([models.Post(title = "avengers", content = "cap", owner_id = test_user['id']),
    #                  models.Post(title = "lol", content = "lpplpl", owner_id = test_user['id'])])
    session.commit()
    post = session.query(models.Post).all()
    return post