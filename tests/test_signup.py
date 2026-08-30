import unittest
from app import app
from db import Session, Base, engine
from models import User


class AuthTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()
        app.config["TESTING"] = True

    def tearDown(self):
        db = Session()
        db.query(User).filter(User.username == "demo_user").delete()
        db.commit()
        db.close()

    def test_landing_page(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Supercharged by AI", r.data)

    def test_login_page(self):
        r = self.client.get("/login")
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Welcome Back", r.data)

    def test_signup_page(self):
        r = self.client.get("/signup")
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Create Account", r.data)

    def test_signup_works(self):
        r = self.client.post("/signup", data={
            "fullname": "Demo User", "username": "demo_user",
            "email": "demo@example.com", "password": "secret123",
            "confirm_password": "secret123"
        }, follow_redirects=True)
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Account created", r.data)

    def test_password_mismatch(self):
        r = self.client.post("/signup", data={
            "fullname": "Demo User", "username": "demo_user",
            "email": "demo@example.com", "password": "secret123",
            "confirm_password": "wrong"
        }, follow_redirects=True)
        self.assertIn(b"Passwords do not match", r.data)

    def test_dashboard_needs_login(self):
        r = self.client.get("/dashboard", follow_redirects=True)
        self.assertIn(b"log in", r.data)

    def test_logout(self):
        self.client.post("/signup", data={
            "fullname": "Demo User", "username": "demo_user",
            "email": "demo@example.com", "password": "secret123",
            "confirm_password": "secret123"
        })
        r = self.client.get("/logout", follow_redirects=True)
        self.assertIn(b"logged out", r.data)


if __name__ == "__main__":
    unittest.main()
