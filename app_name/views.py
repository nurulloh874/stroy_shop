from django.shortcuts import render
from .models import Product, BlogPost


def home_view(request):
    return render(request, 'base.html')

def shop_view(request):
    products = Product.objects.all()
    return render(request, 'shop.html', {'products': products})

def about_view(request):
    return render(request, 'about.html')

def blog_view(request):
    posts = BlogPost.objects.all()
    return render(request, 'blog.html', {'posts': posts})

def contact_view(request):
    return render(request, 'contact.html')
