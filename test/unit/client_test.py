from unittest import TestCase

import requests_mock

# from botocore.stub import Stubber
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


# Test the default endpoints
@requests_mock.Mocker()
class TestDefault(TestCase):
    def test_hello_world(self, requests_mock):

        response = client.get("/api/hello")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json(),
            {
                "message": "Hello World!",
            },
        )

    def test_health(self, requests_mock):
        response = client.get("/api/health")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.json(), {"message": "OK"})
