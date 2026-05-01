from django.db import models

# Create your models here.

class Hotel(models.Model):
    hotel_name = models.CharField(max_length=255)
    harga = models.IntegerField()
    rating = models.FloatField()
    lokasi = models.CharField(max_length=255)
    review = models.TextField()
