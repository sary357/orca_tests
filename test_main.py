from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_hello_returns_200_and_message():
    response = client.post("/", json={"name": "小明"})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, 小明"}


def test_missing_name_returns_400():
    response = client.post("/", json={})
    assert response.status_code == 400


def test_wrong_type_name_returns_400():
    response = client.post("/", json={"name": 123})
    assert response.status_code == 400


def test_missing_name_with_extra_field_returns_400():
    response = client.post("/", json={"foo": "bar"})
    assert response.status_code == 400


def test_name_with_extra_field_returns_400():
    response = client.post("/", json={"name": "小明", "foo": "bar"})
    assert response.status_code == 400


def test_invalid_json_body_returns_400():
    response = client.post(
        "/", data="not a json", headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 400


def test_get_method_returns_400():
    response = client.get("/")
    assert response.status_code == 400


def test_put_method_returns_400():
    response = client.put("/")
    assert response.status_code == 400


def test_patch_method_returns_400():
    response = client.patch("/")
    assert response.status_code == 400


def test_delete_method_returns_400():
    response = client.delete("/")
    assert response.status_code == 400
