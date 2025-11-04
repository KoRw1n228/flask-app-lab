import unittest
from app import app # Імпортуємо наш головний додаток 'app'

class FlaskAppTestCase(unittest.TestCase):
    
    def setUp(self):
        """Налаштування перед кожним тестом."""
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_greetings_page(self):
        """Тест маршруту /users/hi/<name>."""
        # Ми перевіряємо шлях /users/hi/John, бо зареєстрували 'users_bp' з префіксом '/users'
        response = self.client.get("/users/hi/John?age=30")
        self.assertEqual(response.status_code, 200) # 1. Чи сторінка взагалі відкрилась?
        self.assertIn(b"JOHN", response.data) # 2. Чи є на сторінці ім'я у верхньому регістрі?
        self.assertIn(b"30", response.data) # 3. Чи є на сторінці вік?

    def test_admin_page(self):
        """Тест маршруту /users/admin, який перенаправляє."""
        response = self.client.get("/users/admin", follow_redirects=True)
        self.assertEqual(response.status_code, 200) # 1. Чи відкрилась сторінка *після* редиректу?
        self.assertIn(b"ADMINISTRATOR", response.data) # 2. Чи є там правильне ім'я?
        self.assertIn(b"45", response.data) # 3. Чи є там правильний вік?

if __name__ == "__main__":
    unittest.main()