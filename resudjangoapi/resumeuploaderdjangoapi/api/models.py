from django.db import models

# Create your models here.
STATE_CHOICES = ((
                ('bihar','bihar'),
                 ('delhi','delhi'),
                 ('rajasthan','rajasthan'),
                 ('uttarpradesh','uttarpradesh')
                  ))


class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    dob = models.DateTimeField(auto_now_add=True)
    state = models.CharField(choices= STATE_CHOICES, max_length=100)
    gender = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    pimage = models.ImageField(upload_to='pimages',blank=True)
    rdoc = models.FileField(upload_to='rdocs',blank=True)
    







