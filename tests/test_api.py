import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    """Un client de test relié à une base SQLite temporaire et vide."""
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "test.db")})
    return app.test_client()


def add_task(client, title="Apprendre Docker"):
    """Fonction utilitaire : crée une tâche et la retourne."""
    return client.post("/tasks/", json={"title": title}).get_json()


def test_list_is_empty_at_start(client):
    response = client.get("/tasks/")

    assert response.status_code == 200
    assert response.get_json() == []


def test_create_task(client):
    response = client.post(
        "/tasks/", json={"title": "Apprendre Docker", "description": "Phase 5"}
    )

    assert response.status_code == 201
    task = response.get_json()
    assert task["title"] == "Apprendre Docker"
    assert task["description"] == "Phase 5"
    assert not task["done"]


def test_list_tasks(client):
    add_task(client, "A")
    add_task(client, "B")

    response = client.get("/tasks/")

    assert response.status_code == 200
    assert {task["title"] for task in response.get_json()} == {"A", "B"}


def test_get_task(client):
    task = add_task(client)

    response = client.get(f"/tasks/{task['id']}")

    assert response.status_code == 200
    assert response.get_json()["title"] == "Apprendre Docker"


def test_update_task(client):
    task = add_task(client)

    response = client.put(f"/tasks/{task['id']}", json={"done": True})

    assert response.status_code == 200
    assert response.get_json()["done"]
    assert response.get_json()["title"] == "Apprendre Docker"


def test_delete_task(client):
    task = add_task(client)

    response = client.delete(f"/tasks/{task['id']}")

    assert response.status_code == 200
    assert client.get(f"/tasks/{task['id']}").status_code == 404


@pytest.mark.parametrize("method", ["get", "put", "delete"])
def test_unknown_task_returns_404(client, method):
    send = getattr(client, method)

    response = send("/tasks/999", json={"title": "x"})

    assert response.status_code == 404


@pytest.mark.parametrize(
    "payload",
    [{}, {"description": "sans titre"}, {"title": None}, {"title": "   "}],
)
def test_create_invalid_task_returns_400(client, payload):
    response = client.post("/tasks/", json=payload)

    assert response.status_code == 400


def test_create_without_json_returns_400(client):
    response = client.post("/tasks/", data="bonjour")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_update_with_null_title_returns_400(client):
    task = add_task(client)

    response = client.put(f"/tasks/{task['id']}", json={"title": None})

    assert response.status_code == 400