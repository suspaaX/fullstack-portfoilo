from django.contrib import admin
from .models import Contact

# Register your models here.

admin.site.site_header = "Vandana Gas Agency Admin"
admin.site.site_title = "Vandana Gas Agency Admin Portal"
admin.site.index_title = "Welcome to Vanadana Gas Agency"



class ContactAdmin(admin.ModelAdmin):
    list_display = ('id','name','email','date','phone' ,'desc')

admin.site.register(Contact,ContactAdmin)
















