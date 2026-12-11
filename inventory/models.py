from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Customer(models.Model):
    name = models.CharField(max_length = 200)
    email = models.EmailField(unique = True)

    def __str__(self):
            return self.name    
     
class Order(models.Model):
     customer = models.ForeignKey(Customer, on_delete = models.PROTECT)
     created_at = models.DateTimeField(auto_now_add = True)

class OrderItem(models.Model):
     order = models.ForeignKey(Order, on_delete = models.CASCADE)
     product = models.ForeignKey(Product, on_delete = models.PROTECT)
     quantity = models.PositiveIntegerField()
     unit_price =  models.DecimalField(max_digits=10, decimal_places=2)