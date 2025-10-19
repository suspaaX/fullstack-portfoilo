from django.contrib import admin
from .models import Profile

# Register your models here.

class PorfileAdmin(admin.ModelAdmin):
    list_display = ["id","name","email","dob","state","gender","location","pimage","rdoc"]
    
admin.site.register(Profile,PorfileAdmin)



