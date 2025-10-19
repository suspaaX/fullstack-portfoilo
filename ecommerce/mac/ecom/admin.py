from django.contrib import admin
from .models import Product

# Register your models here.

# class ProdouctAdmin(Admin.model)
#     list_view = {''}


admin.site.register(Product)
