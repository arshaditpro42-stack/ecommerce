from django.db import models

# Create your models here.

from django.contrib.auth.models import User
from shop.models import Product
class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=0)
    date_added=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.product.name

    def subtotal(self):
        return self.quantity*self.product.price
    

class Order(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    order_id=models.CharField()
    amount=models.IntegerField(default=0)
    ordered_date=models.DateTimeField(auto_now_add=True)
    payment_method=models.CharField()
    address=models.TextField()
    phone=models.IntegerField()
    is_ordered=models.BooleanField(default=False)
    delivery_status=models.CharField(default="pending")

      
    def __str__(self):
        return self.order_id
class Order_items(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items")
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    
    def __str__(self):
        return self.order.order_id