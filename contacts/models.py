import datetime
from django.db import models

# Create your models here.
class Contact(models.Model):
    listings=models.CharField(max_length=200)
    listing_id=models.IntegerField()
    name=models.CharField(max_length=200)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    message=models.TextField(max_length=250,blank=True)
    contact_date=models.TimeField(auto_now=True,blank=True)
    user_id=models.IntegerField(blank=True)
    def __str__(self):
        return self.name


