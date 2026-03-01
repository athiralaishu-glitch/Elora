from django.db import models


class CategoryDB(models.Model):
    CategoryName=models.CharField(max_length=100,unique=True)
    Description=models.TextField()
    CategoryImage=models.ImageField(upload_to='categories')

class ProductDB(models.Model):
    ProductName=models.CharField(max_length=100,unique=True)
    Description = models.TextField()
    Price = models.IntegerField()
    Category_Name = models.CharField(max_length=100)
    Product_Image = models.ImageField(upload_to='products')
