
import json
from database import get_connection, init_db


PRODUCTS = [
    # 1. Electronics
    {
        "name": "Samsung Galaxy A55",
        "category": "electronics",
        "brand": "Samsung",
        "price": 18500000,
        "description": "گوشی هوشمند با نمایشگر AMOLED و دوربین باکیفیت",
        "features": {
            "type": "smartphone",
            "screen": "6.6 inch AMOLED",
            "ram": "8GB",
            "storage": "128GB",
            "battery": "5000mAh"
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Xiaomi Redmi Note 13",
        "category": "electronics",
        "brand": "Xiaomi",
        "price": 12500000,
        "description": "گوشی اقتصادی با نمایشگر باکیفیت",
        "features": {
            "type": "smartphone",
            "screen": "AMOLED",
            "ram": "8GB",
            "storage": "256GB",
            "battery": "5000mAh"
        },
        "rating": 4.3,
        "stock": 1
    },
    {
        "name": "Lenovo IdeaPad Slim 3",
        "category": "electronics",
        "brand": "Lenovo",
        "price": 42000000,
        "description": "لپ تاپ مناسب کارهای روزمره و دانشجویی",
        "features": {
            "type": "laptop",
            "processor": "Intel Core i5",
            "ram": "8GB",
            "storage": "512GB SSD",
            "weight": "1.6kg"
        },
        "rating": 4.4,
        "stock": 1
    },
    {
        "name": "Sony WH-CH520",
        "category": "electronics",
        "brand": "Sony",
        "price": 2800000,
        "description": "هدفون بی سیم سبک با شارژدهی طولانی",
        "features": {
            "type": "headphone",
            "wireless": True,
            "battery_hours": 50,
            "weight": "147g",
            "noise_cancelling": False
        },
        "rating": 4.6,
        "stock": 1
    },
    {
        "name": "Logitech G102",
        "category": "electronics",
        "brand": "Logitech",
        "price": 1200000,
        "description": "ماوس گیمینگ سیمی با حسگر دقیق",
        "features": {
            "type": "mouse",
            "connection": "wired",
            "dpi": 8000,
            "rgb": True,
            "weight": "85g"
        },
        "rating": 4.5,
        "stock": 1
    },

    # 2. Home and Kitchen
    {
        "name": "Philips HD9252 Airfryer",
        "category": "home",
        "brand": "Philips",
        "price": 8500000,
        "description": "سرخ کن بدون روغن مناسب آشپزی سالم",
        "features": {
            "type": "air_fryer",
            "capacity": "4.1L",
            "power": "1400W",
            "digital_display": True
        },
        "rating": 4.7,
        "stock": 1
    },
    {
        "name": "Bosch TSM6A013B Grinder",
        "category": "home",
        "brand": "Bosch",
        "price": 2200000,
        "description": "آسیاب برقی جمع و جور برای مصارف خانگی",
        "features": {
            "type": "coffee_grinder",
            "power": "180W",
            "capacity": "75g",
            "material": "stainless steel"
        },
        "rating": 4.4,
        "stock": 1
    },
    {
        "name": "Tefal Easy Fry Grill",
        "category": "home",
        "brand": "Tefal",
        "price": 9200000,
        "description": "دستگاه پخت و گریل چندکاره",
        "features": {
            "type": "air_fryer",
            "capacity": "4.2L",
            "power": "1550W",
            "grill": True
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Xiaomi Mi Robot Vacuum",
        "category": "home",
        "brand": "Xiaomi",
        "price": 18500000,
        "description": "جارو رباتیک هوشمند برای نظافت منزل",
        "features": {
            "type": "robot_vacuum",
            "navigation": "laser",
            "app_control": True,
            "smart_mapping": True
        },
        "rating": 4.6,
        "stock": 1
    },
    {
        "name": "Panasonic MX-EX1081",
        "category": "home",
        "brand": "Panasonic",
        "price": 3800000,
        "description": "مخلوط کن خانگی برای تهیه نوشیدنی و مواد غذایی",
        "features": {
            "type": "blender",
            "power": "450W",
            "capacity": "1.0L",
            "speed_levels": 2
        },
        "rating": 4.2,
        "stock": 1
    },

    # 3. Fashion
    {
        "name": "Nike Revolution 7",
        "category": "fashion",
        "brand": "Nike",
        "price": 4800000,
        "description": "کفش سبک مناسب پیاده روی و استفاده روزمره",
        "features": {
            "type": "shoes",
            "gender": "unisex",
            "material": "mesh",
            "usage": "running"
        },
        "rating": 4.6,
        "stock": 1
    },
    {
        "name": "Adidas Essentials Hoodie",
        "category": "fashion",
        "brand": "Adidas",
        "price": 3200000,
        "description": "هودی راحت و مناسب استفاده روزمره",
        "features": {
            "type": "hoodie",
            "material": "cotton blend",
            "season": "autumn_winter",
            "style": "casual"
        },
        "rating": 4.4,
        "stock": 1
    },
    {
        "name": "Levi's 511 Jeans",
        "category": "fashion",
        "brand": "Levi's",
        "price": 3900000,
        "description": "شلوار جین با برش اسلیم",
        "features": {
            "type": "jeans",
            "fit": "slim",
            "material": "denim",
            "style": "casual"
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Casio MTP-V001 Watch",
        "category": "fashion",
        "brand": "Casio",
        "price": 2600000,
        "description": "ساعت مچی کلاسیک با طراحی ساده",
        "features": {
            "type": "watch",
            "movement": "quartz",
            "display": "analog",
            "style": "classic"
        },
        "rating": 4.3,
        "stock": 1
    },
    {
        "name": "Puma Phase Backpack",
        "category": "fashion",
        "brand": "Puma",
        "price": 2100000,
        "description": "کوله پشتی سبک برای مدرسه و استفاده روزمره",
        "features": {
            "type": "backpack",
            "capacity": "22L",
            "material": "polyester",
            "usage": "daily"
        },
        "rating": 4.2,
        "stock": 1
    },

    # 4. Sports and Fitness
    {
        "name": "Nike Training Dumbbell",
        "category": "sports",
        "brand": "Nike",
        "price": 1800000,
        "description": "دمبل مناسب تمرینات قدرتی خانگی",
        "features": {
            "type": "dumbbell",
            "weight_kg": 5,
            "material": "rubber coated",
            "usage": "strength training"
        },
        "rating": 4.4,
        "stock": 1
    },
    {
        "name": "Adidas Yoga Mat",
        "category": "sports",
        "brand": "Adidas",
        "price": 1400000,
        "description": "زیرانداز مناسب یوگا و تمرینات کششی",
        "features": {
            "type": "yoga_mat",
            "thickness_mm": 8,
            "material": "TPE",
            "anti_slip": True
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Decathlon Resistance Bands",
        "category": "sports",
        "brand": "Decathlon",
        "price": 850000,
        "description": "کش مقاومتی مناسب تمرینات قدرتی و اصلاحی",
        "features": {
            "type": "resistance_band",
            "levels": 3,
            "material": "latex",
            "portable": True
        },
        "rating": 4.3,
        "stock": 1
    },
    {
        "name": "Xiaomi Smart Band 9",
        "category": "sports",
        "brand": "Xiaomi",
        "price": 2500000,
        "description": "مچ بند هوشمند برای پایش فعالیت های ورزشی",
        "features": {
            "type": "fitness_band",
            "display": "AMOLED",
            "battery_days": 21,
            "water_resistance": "5ATM",
            "heart_rate": True
        },
        "rating": 4.7,
        "stock": 1
    },
    {
        "name": "Reebok Training Gloves",
        "category": "sports",
        "brand": "Reebok",
        "price": 950000,
        "description": "دستکش ورزشی برای تمرین با وزنه",
        "features": {
            "type": "training_gloves",
            "material": "synthetic leather",
            "palm_padding": True,
            "usage": "gym"
        },
        "rating": 4.2,
        "stock": 1
    },

    # 5. Books and Stationery
    {
        "name": "Clean Code",
        "category": "books",
        "brand": "Robert C. Martin",
        "price": 650000,
        "description": "کتاب اصول نوشتن کد تمیز و قابل نگهداری",
        "features": {
            "type": "programming_book",
            "language": "English",
            "subject": "software engineering",
            "format": "paperback"
        },
        "rating": 4.8,
        "stock": 1
    },
    {
        "name": "Atomic Habits",
        "category": "books",
        "brand": "James Clear",
        "price": 480000,
        "description": "کتاب شکل گیری عادت های کوچک و موثر",
        "features": {
            "type": "self_help_book",
            "language": "Persian",
            "subject": "personal development",
            "format": "paperback"
        },
        "rating": 4.7,
        "stock": 1
    },
    {
        "name": "Oxford Advanced Learner's Dictionary",
        "category": "books",
        "brand": "Oxford",
        "price": 1200000,
        "description": "فرهنگ لغت پیشرفته زبان انگلیسی",
        "features": {
            "type": "dictionary",
            "language": "English",
            "edition": "10th",
            "subject": "language learning"
        },
        "rating": 4.6,
        "stock": 1
    },
    {
        "name": "Moleskine Classic Notebook",
        "category": "books",
        "brand": "Moleskine",
        "price": 950000,
        "description": "دفتر یادداشت با طراحی کلاسیک",
        "features": {
            "type": "notebook",
            "size": "A5",
            "pages": 192,
            "cover": "hardcover"
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Parker Jotter Pen",
        "category": "books",
        "brand": "Parker",
        "price": 750000,
        "description": "خودکار فلزی با طراحی ساده و رسمی",
        "features": {
            "type": "pen",
            "material": "stainless steel",
            "ink": "blue",
            "refillable": True
        },
        "rating": 4.5,
        "stock": 1
    },

    # 6. Beauty and Personal Care
    {
        "name": "CeraVe Moisturizing Cream",
        "category": "beauty",
        "brand": "CeraVe",
        "price": 1100000,
        "description": "کرم مرطوب کننده مناسب مراقبت روزانه پوست",
        "features": {
            "type": "moisturizer",
            "skin_type": "dry",
            "fragrance_free": True,
            "volume": "340g"
        },
        "rating": 4.7,
        "stock": 1
    },
    {
        "name": "Neutrogena Hydro Boost",
        "category": "beauty",
        "brand": "Neutrogena",
        "price": 950000,
        "description": "ژل آبرسان با بافت سبک",
        "features": {
            "type": "moisturizer",
            "skin_type": "normal",
            "texture": "gel",
            "volume": "50ml"
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Philips OneBlade QP2520",
        "category": "beauty",
        "brand": "Philips",
        "price": 3200000,
        "description": "ماشین اصلاح مناسب مرتب کردن موهای صورت",
        "features": {
            "type": "trimmer",
            "rechargeable": True,
            "wet_dry": True,
            "battery_minutes": 45
        },
        "rating": 4.5,
        "stock": 1
    },
    {
        "name": "Oral-B Pro 3 Electric Toothbrush",
        "category": "beauty",
        "brand": "Oral-B",
        "price": 2800000,
        "description": "مسواک برقی با فناوری چرخشی",
        "features": {
            "type": "electric_toothbrush",
            "pressure_sensor": True,
            "timer": True,
            "rechargeable": True
        },
        "rating": 4.6,
        "stock": 1
    },
    {
        "name": "Garnier Micellar Water",
        "category": "beauty",
        "brand": "Garnier",
        "price": 450000,
        "description": "محلول پاک کننده آرایش و آلودگی پوست",
        "features": {
            "type": "micellar_water",
            "skin_type": "sensitive",
            "fragrance_free": True,
            "volume": "400ml"
        },
        "rating": 4.4,
        "stock": 1
    }
]


def seed_products():
    init_db()

    connection = get_connection()
    cursor = connection.cursor()

    # جلوگیری از ثبت تکراری محصولات
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_products_unique_name
        ON products(name)
    """)

    inserted = 0

    for product in PRODUCTS:
        cursor.execute("""
            INSERT OR IGNORE INTO products (
                name,
                category,
                brand,
                price,
                description,
                features,
                rating,
                stock,
                image
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            product["name"],
            product["category"],
            product["brand"],
            product["price"],
            product["description"],
            json.dumps(product["features"], ensure_ascii=False),
            product["rating"],
            product["stock"],
            None
        ))

        inserted += cursor.rowcount

    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM products")
    total = cursor.fetchone()[0]

    connection.close()

    print("-" * 40)
    print("SmartShop AI - Product Seeder")
    print("-" * 40)
    print(f"New products inserted: {inserted}")
    print(f"Total products in database: {total}")
    print("-" * 40)


if __name__ == "__main__":
    seed_products()
