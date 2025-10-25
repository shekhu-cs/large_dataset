from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, db_index=True)
    price = models.IntegerField(max_length=50, db_index=True)
    stock = models.CharField(max_length=100)
    created_at = models.DateTimeField()