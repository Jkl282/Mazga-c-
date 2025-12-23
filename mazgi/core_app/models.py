from django.db import models

class Server(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название сервера")
    players_count = models.IntegerField(verbose_name="Игроков в игре")
    image_url = models.URLField(verbose_name="Ссылка на картинку", max_length=1000)
    video_url = models.URLField(verbose_name="Ссылка на видео (mp4/webm)", blank=True, null=True)
    is_special = models.BooleanField(default=False, verbose_name="Особая карточка (Zeus)?")
    
    # Поле для IP адреса (по умолчанию будет заглушка)
    ip_address = models.CharField(
        max_length=100, 
        verbose_name="IP Адрес", 
        default="connect 46.174.52.109:27032" 
    )

    # Категории (чтобы работали фильтры и не было ошибок)
    CATEGORY_CHOICES = [
        ('Public', 'Public'),
        ('DM', 'DM'),
        ('Duels', 'Duels'),
        ('Retake', 'Retake'),
        ('Surf', 'Surf'),
        ('Skin Inspect', 'Skin Inspect'),
        ('HNS', 'HNS'),
        ('Bhop', 'Bhop'),
    ]
    category = models.CharField(
        max_length=50, 
        choices=CATEGORY_CHOICES, 
        default='Public', 
        verbose_name="Категория"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Сервер"
        verbose_name_plural = "Сервера"

        # --- НОВАЯ МОДЕЛЬ ДЛЯ МАГАЗИНА ---
class ShopItem(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название товара (напр. VIP Gold)")
    price = models.IntegerField(verbose_name="Цена (в монетах 🪙)")
    image_url = models.URLField(verbose_name="Ссылка на картинку товара")
    
    CATEGORY_CHOICES = [
        ('VIP', 'VIP Статусы'),
        ('Skins', 'Скины и Модели'),
        ('Other', 'Прочее'),
    ]
    category = models.CharField(
        max_length=50, 
        choices=CATEGORY_CHOICES, 
        default='Other', 
        verbose_name="Категория товара"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Товар в магазине"
        verbose_name_plural = "Магазин (Товары)"