import os
import django


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "brain_parser.settings")
django.setup()

from products.models import Product

def save_product(data: dict):
    """
    Зберігає товар 
    """
    product = Product.objects.create(
        full_name=data.get("full_name"),
        color=data.get("color"),
        memory=data.get("memory"),
        seller=data.get("seller"),
        price_regular=data.get("price_regular"),
        price_discount=data.get("price_discount"),
        photos=data.get("photos", []),
        product_code=data.get("product_code"),
        reviews_count=data.get("reviews_count"),
        series=data.get("series"),
        screen_size=data.get("screen_size"),
        resolution=data.get("resolution"),
        characteristics=data.get("characteristics", {}),
    )
    print(f"✅ Товар збережено: {product.full_name}")


if __name__ == "__main__":
    sample_data = {
        "full_name": "Apple iPhone 15 128GB Black",
        "color": "Black",
        "memory": "128GB",
        "seller": "Brain",
        "price_regular": 42999.00,
        "price_discount": 39999.00,
        "photos": ["https://example.com/img1.jpg", "https://example.com/img2.jpg"],
        "product_code": "1145443",
        "reviews_count": 25,
        "series": "iPhone 15",
        "screen_size": "6.1\"",
        "resolution": "2556x1179",
        "characteristics": {"CPU": "A16 Bionic", "OS": "iOS 17"},
    }
    save_product(sample_data)