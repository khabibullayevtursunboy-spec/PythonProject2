from django.db import models

class Talaba(models.Model):
    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)
    yosh = models.PositiveIntegerField()
    kurs = models.CharField(max_length=50)
    email = models.EmailField()

    def __str__(self):
        return f"{self.ism} {self.familiya}"