import pytest

from app import create_app


@pytest.mark.parametrize(
    "payload",
    [["une", "liste"], {"description": 123}, {"done": "oui"}],
)
def test_update_invalid_data_returns_400(tmp_path, payload):
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "test.db")})
    client = app.test_client()
    task = client.post("/tasks/", json={"title": "A"}).get_json()

    response = client.put(f"/tasks/{task['id']}", json=payload)

    assert response.status_code == 400