import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)

@patch("app.tasks.email_tasks.send_email_async.delay")
def test_create_ticket(mock_send_email):
    response = client.post("/tickets/create")

    assert response.status_code == 200
    assert response.json() == {"message": "Ticket created and email sent in background."}

    # Check that the background task was called once
    mock_send_email.assert_called_once()


@patch("app.tasks.email_tasks.send_email_async.delay")
def test_assign_ticket(mock_send_email):
    response = client.post("/tickets/assign")

    assert response.status_code == 200
    assert response.json() == {"message": "Ticket assigned and agent notified."}

    # Check that the background task was called once
    mock_send_email.assert_called_once()


@patch("app.tasks.email_tasks.send_email_async.delay")
def test_resolve_ticket(mock_send_email):
    response = client.post("/tickets/resolve")

    assert response.status_code == 200
    assert response.json() == {"message": "Ticket resolved and customer notified."}

    # Check that the background task was called once
    mock_send_email.assert_called_once()
