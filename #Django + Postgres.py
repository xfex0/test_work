#Django + Postgres

import csv
from django.core.management.base import BaseCommand
from products.models import Product

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        with open("products.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["title", "price", "code", "photos", "chars"])
            for p in Product.objects.all():
                writer.writerow([p.title, p.price, p.code, p.photos, p.chars])