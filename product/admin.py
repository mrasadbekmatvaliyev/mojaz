from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "image_url", "description")
    search_fields = ("name",)
    list_filter = ("price",)
