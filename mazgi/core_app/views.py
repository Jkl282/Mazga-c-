from django.shortcuts import render
from .models import Server, ShopItem

# Главная страница
def index(request):
    servers = Server.objects.all()
    return render(request, 'index.html', {'servers': servers})

# Магазин
def shop_view(request):
    items = ShopItem.objects.all()
    return render(request, 'shop.html', {'items': items})
# ... старый код ...

def premium_view(request):
    return render(request, 'premium.html')