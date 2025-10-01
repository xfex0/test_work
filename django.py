from django.db import models

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'brainshop',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


class Product(models.Model):
    full_name = models.CharField(max_length=255)
    color = models.CharField(max_length=100, null=True, blank=True)
    memory = models.CharField(max_length=100, null=True, blank=True)
    seller = models.CharField(max_length=255, null=True, blank=True)
    price_regular = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    price_discount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    photos = models.JSONField(default=list)  
    product_code = models.CharField(max_length=100, null=True, blank=True)
    reviews_count = models.IntegerField(null=True, blank=True)
    series = models.CharField(max_length=100, null=True, blank=True)
    screen_size = models.CharField(max_length=100, null=True, blank=True)
    resolution = models.CharField(max_length=100, null=True, blank=True)
    characteristics = models.JSONField(default=dict) 

    def __str__(self):
        return self.full_name