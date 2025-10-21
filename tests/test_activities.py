from fastapi.testclient import TestClient
from src.app import app, activities

client = TestClient(app)


def test_get_activities():
    resp = client.get('/activities')
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, dict)
    # Ensure a known activity exists
    assert 'Chess Club' in data


def test_signup_and_unregister():
    activity = 'Chess Club'
    email = 'testuser@example.com'

    # Ensure email not already present
    if email in activities[activity]['participants']:
        activities[activity]['participants'].remove(email)

    # Signup
    resp = client.post(f"/activities/{activity}/signup?email={email}")
    assert resp.status_code == 200
    assert email in activities[activity]['participants']

    # Signup duplicate should fail
    resp2 = client.post(f"/activities/{activity}/signup?email={email}")
    assert resp2.status_code == 400

    # Unregister
    resp3 = client.delete(f"/activities/{activity}/participants?email={email}")
    assert resp3.status_code == 200
    assert email not in activities[activity]['participants']

    # Unregister again should 404
    resp4 = client.delete(f"/activities/{activity}/participants?email={email}")
    assert resp4.status_code == 404
