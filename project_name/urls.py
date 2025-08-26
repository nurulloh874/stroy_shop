from django.contrib import admin
from django.urls import path,include
from app_name.views import home_view, shop_view, about_view, blog_view, contact_view  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_name.urls'))  # app_name.urls faylini chaqirish
]

