import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mazgi.settings')
django.setup()

from core_app.models import ShopItem

# 1. ЧИСТИМ
print("Удаляю старые товары...")
ShopItem.objects.all().delete()

# 2. СПИСОК (ВСЕ ССЫЛКИ ДЛИННЫЕ, НО ТЕПЕРЬ ОНИ ВЛЕЗУТ)
items = [
    # НОЖИ
    ("Karambit | Doppler", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),
    ("M9 Bayonet | Lore", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),
    ("Butterfly Knife | Fade", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),
    ("Skeleton Knife | Crimson Web", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgposL_xpUVh3SzbdhV96NbplYyxkPT6MqizqX9Q5vp9g-7J4cKh2gzt-RE9Y2r1d4fDcwJtZFGE-gS7w-u80Me075rOziQyvSAq5XfVm0CpwUYb317l5O0/360fx360f", "Skins"),
    ("Talon Knife | Marble Fade", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),
    ("Karambit | Autotronic", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),
    ("M9 Bayonet | Doppler", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),
    ("Butterfly Knife | Tiger Tooth", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpovbSsLw952M7EdDBP7c6xh7-FnvD8J6jFhGJB7Pp8i_vD_ID4j6qln124l1luYmD7I4fBcwE8ZVvW_we9wO_n1p65uJqbyyZ9-n51YwXlYJI/360fx360f", "Skins"),

    # ПЕРЧАТКИ
    ("Sport Gloves | Pandora's Box", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpav59kZTZp1r_JbzhQ7c-jm5SYqOD1JbTck29Y_cg_2-yW8d6m2QHgqRBqY2n1LdCRcVQ3aF_U-1Dqxe_n05O0u5TJn3Q16yBw5mGdwUIuR_W0rQ/360fx360f", "Skins"),
    ("Specialist Gloves | Crimson Kimono", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpav59kZTZp1r_JbzhQ7c-jm5SYqOD1JbTck29Y_cg_2-yW8d6m2QHgqRBqY2n1LdCRcVQ3aF_U-1Dqxe_n05O0u5TJn3Q16yBw5mGdwUIuR_W0rQ/360fx360f", "Skins"),
    ("Sport Gloves | Vice", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpav59kZTZp1r_JbzhQ7c-jm5SYqOD1JbTck29Y_cg_2-yW8d6m2QHgqRBqY2n1LdCRcVQ3aF_U-1Dqxe_n05O0u5TJn3Q16yBw5mGdwUIuR_W0rQ/360fx360f", "Skins"),
    ("Driver Gloves | King Snake", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpav59kZTZp1r_JbzhQ7c-jm5SYqOD1JbTck29Y_cg_2-yW8d6m2QHgqRBqY2n1LdCRcVQ3aF_U-1Dqxe_n05O0u5TJn3Q16yBw5mGdwUIuR_W0rQ/360fx360f", "Skins"),
    ("Moto Gloves | Spearmint", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpav59kZTZp1r_JbzhQ7c-jm5SYqOD1JbTck29Y_cg_2-yW8d6m2QHgqRBqY2n1LdCRcVQ3aF_U-1Dqxe_n05O0u5TJn3Q16yBw5mGdwUIuR_W0rQ/360fx360f", "Skins"),
    ("Specialist Gloves | Emerald Web", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpav59kZTZp1r_JbzhQ7c-jm5SYqOD1JbTck29Y_cg_2-yW8d6m2QHgqRBqY2n1LdCRcVQ3aF_U-1Dqxe_n05O0u5TJn3Q16yBw5mGdwUIuR_W0rQ/360fx360f", "Skins"),

    # ВИНТОВКИ
    ("AWP | Dragon Lore", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot621FAR17PLfYQJD_9W7m5a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),
    ("AWP | Gungnir", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot621FAR17PLfYQJD_9W7m5a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),
    ("AWP | Medusa", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot621FAR17PLfYQJD_9W7m5a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),
    ("M4A4 | Howl", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpou-6kejhz2v_Nfz5H_uO1gb-Gw_alIITEhG9u5Mx2gv2P8I6siIGx8xZpYjylIo-TIFc4YQmB-1K6w-7v0ce9vpvKznRiuCQ8pSGKw-733lo/360fx360f", "Skins"),
    ("AK-47 | Gold Arabesque", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot7HxfDhjxszJemkV09-5lpKKqPv9NLPF2G0E7sZ03L-W8dmj2wXsqRE9Mm2id9SWJgVqYQzX-lS8w7-7g5W5vp_Mz3Fk7D5iuyjS-99u_w/360fx360f", "Skins"),
    ("AK-47 | Wild Lotus", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot7HxfDhjxszJemkV09-5lpKKqPv9NLPF2G0E7sZ03L-W8dmj2wXsqRE9Mm2id9SWJgVqYQzX-lS8w7-7g5W5vp_Mz3Fk7D5iuyjS-99u_w/360fx360f", "Skins"),
    ("M4A1-S | Printstream", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpou-6kejhz2v_Nfz5H_uO1gb-Gw_alIITEhG9u5Mx2gv2P8I6siIGx8xZpYjylIo-TIFc4YQmB-1K6w-7v0ce9vpvKznRiuCQ8pSGKw-733lo/360fx360f", "Skins"),
    ("AK-47 | Fire Serpent", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot7HxfDhjxszJemkV09-5lpKKqPv9NLPF2G0E7sZ03L-W8dmj2wXsqRE9Mm2id9SWJgVqYQzX-lS8w7-7g5W5vp_Mz3Fk7D5iuyjS-99u_w/360fx360f", "Skins"),
    ("AWP | Wildfire", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpot621FAR17PLfYQJD_9W7m5a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),

    # ПИСТОЛЕТЫ
    ("Desert Eagle | Blaze", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgposr-kLAtl7PLfYQJD_9W7m5a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),
    ("Glock-18 | Fade", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgposbaqKAxf0v73efTH9eO7q4a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),
    ("USP-S | Kill Confirmed", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgpoo6m1FBRp3_bGcjhQ09-jq5WYh8j_Orfdq1R68p1z2r2Wptug3g2y_kY9ZWzzLY6WclI6MF3Q_FO9kLq7hpe6uMzOznFhu3QlsCqIm0a3hQYMMLIO0uU6jg/360fx360f", "Skins"),
    ("Desert Eagle | Printstream", "https://community.cloudflare.steamstatic.com/economy/image/-9a81dlWLwJ2UUGcVs_nsVtzdOEdtWwKGZZLQHTxDZ7I56KU0Zwwo4NUX4oFJZEHLbXH5ApeO4YmlhxYQknCRvCo04DEVlxkKgposr-kLAtl7PLfYQJD_9W7m5a0mvLwOq7c2D1SsuByi-jHoNyk3gS1_xJqZzj7I46QdQ44Y13Q_Fm6wO_u15C4uMzNyXFh6yZz4CrczBLlgB9OaPsv26LzB-m91A/360fx360f", "Skins"),

    # VIP
    ("VIP: GOD (30 дней)", "https://img.icons8.com/color/480/crown.png", "VIP"),
    ("VIP: LEGEND (30 дней)", "https://img.icons8.com/fluency/480/diamond.png", "VIP"),
    ("VIP: ELITE (30 дней)", "https://img.icons8.com/fluency/480/star.png", "VIP"),
]

# 3. ДОБАВЛЯЕМ
print("Добавляю товары...")
for name, img, cat in items:
    price = 5000 if cat == "VIP" else random.randint(50, 3000) * 10
    ShopItem.objects.create(title=name, price=price, image_url=img, category=cat)
    print(f"Добавлен: {name}")

print("ГОТОВО!")