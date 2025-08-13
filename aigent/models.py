from django.db import models

# Create your models here.
class Aigent(models.Model):
    title = models.CharField(max_length=1024)
    prompt = models.TextField()
