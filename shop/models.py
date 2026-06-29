from django.db import models

# Create your models here.

class Category(models.Model):
    name=models.CharField()
    image=models.ImageField(upload_to="photo",null=True,blank=True)
    description=models.TextField()

    def __str__(self):
        return self.name
    
class Product(models.Model):
    name=models.CharField()
    image=models.ImageField(upload_to="products",null=True,blank=True)
    description=models.TextField()
    price=models.IntegerField()
    stock=models.IntegerField()
    available=models.BooleanField(default=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name="products")

    created=models.DateTimeField(auto_now_add=True) # one time creating data
    updated=models.DateTimeField(auto_now=True) # any time when we updating the data 