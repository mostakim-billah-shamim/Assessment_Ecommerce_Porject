from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    user_type =[
        ('admin','Admin'),
        ('customer','Customer'),
    ]

    user = models.CharField(max_length=40, choices=user_type)

    def __str__(self):
        return self.username


class AdminModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    name= models.CharField(max_length=120, null=True)
    address= models.CharField(max_length=120, null=True)
    email= models.CharField(max_length=120, null=True)
    contact= models.CharField(max_length=120, null=True)

    def __str__(self):
        return self.name



class CustomerModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    name= models.CharField(max_length=120, null=True)
    address= models.CharField(max_length=120, null=True)
    email= models.CharField(max_length=120, null=True)
    contact= models.CharField(max_length=120, null=True)

    def __str__(self):
        return self.name



class CategoryModel(models.Model):
    name= models.CharField(max_length=120, null=True)
    description= models.TextField(null=True)

    def __str__(self):
        return self.name



class ProductModel(models.Model):
    user = models.ForeignKey(AdminModel, on_delete=models.CASCADE, null=True)
    name= models.CharField(max_length=120, null=True)
    category= models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    price= models.PositiveIntegerField( null=True)
    stock= models.PositiveIntegerField( null=True)
    description= models.TextField(null=True)
    image= models.ImageField(upload_to='media/Product', blank=True)
    time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class OrderModel(models.Model):
    status_type = [
        ('pending','Pending'),
        ('processing','Processing'),
        ('delivered','Delivered'),
    ]
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    user = models.ForeignKey(CustomerModel, on_delete=models.CASCADE)
    status = models.CharField(max_length=40, choices=status_type)
    total= models.PositiveBigIntegerField(null=True)
    quantity= models.PositiveBigIntegerField(null=True)
    time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.total




# Create your models here.
