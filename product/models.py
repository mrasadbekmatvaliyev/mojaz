from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.FloatField()
    image_url = models.URLField()
    description = models.TextField(blank=True)  # yangi maydon

    def __str__(self):
        return self.name
