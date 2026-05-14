from django.db import models

# Create your models here.
class document(models.Model):
    Party_size=models.IntegerField()
    Date=models.DateField()
    Time=models.TimeField()
