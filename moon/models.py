from django.db import models


# Create your models here.
class MoonObject(models.Model):
    name = models.CharField(
        max_length=100
    )
    description= models.TextField()
    diameter = models.FloatField()
    depth = models.FloatField()
    temperature_day = models.IntegerField()
    temperature_night = models.IntegerField()

    def __str__(self):
        return self.name


