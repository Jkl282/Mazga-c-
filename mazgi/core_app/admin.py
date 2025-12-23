from django.contrib import admin
from .models import Server, ShopItem

@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'players_count', 'ip_address')
    list_filter = ('category', 'is_special')
    search_fields = ('title',)

@admin.register(ShopItem)
class ShopItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category')
    list_filter = ('category',)
    search_fields = ('title',)