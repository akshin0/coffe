from django.shortcuts import render
from .models import *


def home(request):
    blogs = Blog.objects.all()
    news = News.objects.all()
    locations = Location.objects.all()
    context = {
        'blogs': blogs,
        'news': news,
        'locations': locations,  
    }
    return render(request, 'index.html' , context)

def menu(request):
    categories   = Menu_category.objects.all()
    products = Product.objects.all()
    items = Item.objects.all()
    locations = Location.objects.all()

    context = {
        'categories': categories,
        'products': products,
        'items': items,
        'locations': locations,
    }
    return render(request, 'meny.html',context ) 


