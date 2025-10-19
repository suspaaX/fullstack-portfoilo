from django.db import models

# Create your models here.


class myuser(models.Model):
    user = models.CharField(max_length=100)
    fname = models.CharField(max_length= 100)
    lname = models.CharField(max_length= 100)
    email = models.CharField(max_length= 100)
    pass1 = models.CharField(max_length= 100)
    pass2 = models.CharField(max_length= 100)

