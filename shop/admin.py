from django.contrib import admin
from .models import Category,Product
# Register your models here.
admin.site.register(Category)

class ProductAdmin(admin.ModelAdmin):
    model = Product
    list_display = [
        'price',
        'size',
        'color',
        'product'
    ]
    list_editable=[
        'price'
    ]
    list_display_links=[
        'color',
        'product'
    ]
    



admin.site.register(Product, ProductAdmin)

























