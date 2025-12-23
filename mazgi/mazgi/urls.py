from django.contrib import admin
from django.urls import path
from core_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('shop/', views.shop_view, name='shop'),
    # ВОТ ЭТУ СТРОКУ ДОБАВИТЬ:
    path('premium/', views.premium_view, name='premium'),
]