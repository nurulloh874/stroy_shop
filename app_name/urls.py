from django.urls import path
from .views import home_view, shop_view, about_view, blog_view, contact_view




urlpatterns = [
    path('', home_view, name='home'),  # Asosiy sahifa
    path('shop/', shop_view, name='shop'),
    path('about/', about_view, name='about'),
    path('blog/', blog_view, name='blog'),
    path('contact/', contact_view, name='contact'),
]