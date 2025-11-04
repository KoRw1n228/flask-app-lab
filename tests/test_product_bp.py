import unittest
from app import app 

class ProductBlueprintTestCase(unittest.TestCase):
    
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_product_list_page(self):
        """Тест сторінки списку товарів /products/."""
        response = self.client.get("/products/")
        self.assertEqual(response.status_code, 200)
        # 'b' означає "байти". HTML-відповіді приходять у байтах.
        self.assertIn(b"Product list", response.data) 
        self.assertIn(b"Laptop", response.data) # Перевіряємо, чи є наш тестовий товар

    def test_product_detail_page(self):
        """Тест сторінки деталей товару /products/<id>."""
        response = self.client.get("/products/123")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Product detail #123", response.data)