from typing import List
from app import schemas
import pytest

def test_get_all_posts(authorized_client, test_post):
    res = authorized_client.get("/posts/")
    assert len(res.json()) == len(test_post)
    assert res.status_code == 200

def get_one_post_not_exist(authorized_client, test_post):
    res = authorized_client.get(f"/posts/{988898}")
    assert res.status_code == 404

# @pytest.mark.parametrize("title, content, published", [
#     ("ll", "lll", True),
#     ("op", "opp", True),
#     ("kk", "kkk", False)
# ])
# def test_create_post(authorized_client, test_user, test_post, title, content, published):
#     res =  authorized_client.post("/posts", json = {"title": title, "content": content, "published": published})
#     created_post = schemas.Post(**res.json())
#     assert res.status_code == 201
#     assert created_post.title == title
#     assert created_post.content == content
#     assert created_post.published == published
#     assert created_post.owner_id == test_post['id']


def test_unauthorized_user_delete_post(client, test_user, test_post):
    res = client.delete(f"/posts/{test_post[0].id}")
    assert res.status_code == 401

def test_delete_post_non_exist(authorized_client, test_user, test_post):
    res = authorized_client.delete(f"/posts/80000")
    assert res.status_code == 404

def test_delete_other_user_post(authorized_client, test_post, test_user):
    res = authorized_client .delete(f"/posts/{test_post[2].id}")
    assert res.status_code == 403

def test_update_post(authorized_client, test_user, test_post):
    data = {
        "title": "a",
        "content": "b",
        "id": test_post[0].id
    }
    res = authorized_client.put(f"/posts/{test_post[0].id}", json = data)
    updated_post = schemas.Post(**res.json())
    assert res.status_code == 200
    assert updated_post.title == data['title']
    assert updated_post.content == data['content']