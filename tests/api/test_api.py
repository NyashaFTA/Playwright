import pytest
from faker import Faker
from playwright.sync_api import APIRequestContext

fake = Faker()


@pytest.mark.api
def test_user_lifecycle_api(api_request_context: APIRequestContext):
    random_name = fake.first_name()
    random_email = fake.unique.email()

    create_payload = {"name": random_name, "email": random_email, "is_active": True}

    post_response = api_request_context.post("/api/v1/users", data=create_payload)
    assert post_response.status == 201, f"Ошибка создания: {post_response.text()}"

    user_data = post_response.json()
    user_id = user_data["id"]
    assert user_data["name"] == random_name
    assert user_data["email"] == random_email

    get_response = api_request_context.get(f"/api/v1/users/{user_id}")
    assert get_response.status == 200
    assert get_response.json()["name"] == random_name

    new_name = fake.first_name()
    patch_payload = {"name": new_name}

    patch_response = api_request_context.patch(
        f"/api/v1/users/{user_id}", data=patch_payload
    )
    assert patch_response.status == 200
    assert patch_response.json()["name"] == new_name

    delete_response = api_request_context.delete(f"/api/v1/users/{user_id}")
    assert delete_response.status == 204
    #
    check_deleted = api_request_context.get(f"/api/v1/users/{user_id}")
    assert check_deleted.status == 404
