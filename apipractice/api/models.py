from django.db import models

# Create your models here.
class users(models.Model):
    age=models.IntegerField()
    name=models.CharField(max_length=100)

    def _str_(self):
        return self.name
    



