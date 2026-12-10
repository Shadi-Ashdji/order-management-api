from django.test import TestCase
from decimal import Decimal
from .models import Product, Customer

class ProductApiTests(TestCase):
    def test_get_lists_saved_product(self):
        Product.objects.create(
            name = "Keyboard",
            sku = "KB-TEST",
            price = Decimal("29.99"),
        )

        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["sku"], "KB-TEST")

    def test_post_rejects_duplicate_sku(self):
        Product.objects.create(
            name="Monitor",
            sku="MON-TEST",
            price=Decimal("149.99"),
        )


        response = self.client.post(
            "/api/products/",
            data={"name": "Second Monitor", "sku": "MON-TEST", "price": "159.99"},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("sku", response.json())
        self.assertEqual(Product.objects.filter(sku="MON-TEST").count(), 1)

    def test_post_creates_product(self):
        response = self.client.post(
            "/api/products/",
            data={"name": "Mouse", "sku": "MOUSE-TEST", "price": "14.99"},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["sku"], "MOUSE-TEST")

        product = Product.objects.get(sku="MOUSE-TEST")
        self.assertEqual(product.price, Decimal("14.99"))

    def test_get_lists_saved_customer(self):
            Customer.objects.create(
                name = "jason",
                email = "jason@mail.com",
            )
    
            response = self.client.get("/api/customers/")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()[0]["email"], "jason@mail.com")

    def test_post_rejects_duplicate_email(self):
            Customer.objects.create(
                name="jason",
                email="jason@mail.com",
            )
    
    
            response = self.client.post(
                "/api/customers/",
                data={"name": "jason", "email": "jason@mail.com"},
                content_type="application/json",
            )
    
            self.assertEqual(response.status_code, 400)
            self.assertIn("email", response.json())
            self.assertEqual(Customer.objects.filter(email="jason@mail.com").count(), 1)

    def test_post_creates_customer(self):
            response = self.client.post(
                "/api/customers/",
                data={"name": "jason", "email": "jason@mail.com"},
                content_type="application/json",
            )
            
            self.assertEqual(response.status_code, 201)
            self.assertEqual(response.json()["email"], "jason@mail.com")
            
            customer = Customer.objects.get(email="jason@mail.com")
            self.assertEqual(customer.name, "jason")
    