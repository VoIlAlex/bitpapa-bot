from starlette.testclient import TestClient

from main import app


def test_api_websocket_ping():
    with TestClient(app).websocket_connect("/api/v1/websocket/ping/") as websocket:
        assert websocket.receive_json() == {"message": "pong"}
