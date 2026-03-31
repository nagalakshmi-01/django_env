from django.db import models

# Create your models here.
class school(models.Model):
    scl_name=models.CharField(max_length=20)
    scl_id=models.IntegerField(unique=True)
    scl_hm=models.CharField(max_length=30)

    