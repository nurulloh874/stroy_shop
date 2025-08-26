from django.contrib import admin
from .models import Product, BlogPost, ContactMessage

admin.site.register(Product)
admin.site.register(BlogPost)
admin.site.register(ContactMessage)