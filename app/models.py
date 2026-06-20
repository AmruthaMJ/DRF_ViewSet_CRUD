from django.db import models

# Create your models here.
class ProductCategory(models.Model):
    pcid=models.IntegerField(primary_key=True)
    Pcategory=models.CharField(max_length=100,unique=True)


    def __str__(self):
        return self.Pcategory
    

class Product(models.Model):
    pcid=models.ForeignKey(ProductCategory,on_delete=models.CASCADE)
    pid=models.IntegerField(unique=True)
    Pname=models.CharField(max_length=100)
    price=models.IntegerField()
    rating=models.IntegerField()
    