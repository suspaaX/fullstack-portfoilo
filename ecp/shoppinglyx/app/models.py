from django.db import models



class customer(models.Model)
user = models.ForeignKey(User, on_delete=models.CASCADE)