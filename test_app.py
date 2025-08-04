import unittest
from app import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_check(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_user_creation(self):
        response = self.client.post('/users', json={
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "testpass123"
        })
        self.assertIn(response.status_code, [200, 201])

if __name__ == '__main__':
    unittest.main()
