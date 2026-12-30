from unittest.mock import patch

from app.app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {
        "status": "healthy",
        "version": "1.0.2"
    }


@patch("app.app.check_database", return_value=True)
def test_home_endpoint(mock_check_database):
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"DevOps Web Application" in response.data
    mock_check_database.assert_called_once()
