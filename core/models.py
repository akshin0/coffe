from django.db import models

# Create your models here.

class News(models.Model):
    img = models.ImageField(upload_to="news")
    title = models.CharField(max_length=100)
    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
   
class Blog(models.Model):
    logo = models.ImageField(upload_to="blog")
    title = models.CharField(max_length=120)
    description = models.TextField()
    img = models.ImageField(upload_to="blog")
    category = models.CharField(max_length=120) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Location(models.Model):
    name = models.CharField(max_length=160)
    adress = models.CharField(max_length=160)
    adress2 = models.CharField(max_length=160)
    number = models.CharField(max_length=160)
    map = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Menu_category(models.Model):
    title = models.CharField(max_length=120)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Product(models.Model):
    title = models.CharField(max_length=120)
    logo = models.ImageField(upload_to="product")
    Menu_category = models.ManyToManyField(Menu_category)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
class Item(models.Model):
    name = models.CharField(max_length=160) 
    large_price = models.DecimalField( max_digits = 5, decimal_places = 2, null=True, blank=True)
    big_price = models.DecimalField( max_digits = 5, decimal_places = 2, null=True, blank=True)
    picture = models.ImageField(upload_to="post")
    title = models.CharField(max_length=120)
    product = models.ManyToManyField(Product)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title 