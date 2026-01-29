from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=80)
    age = models.IntegerField()
    email = models.EmailField()
    place = models.CharField(max_length=80)
    job = models.CharField(max_length=70)
    sal = models.CharField(max_length=80)

    # def __str__(self):
    #     return self.name
