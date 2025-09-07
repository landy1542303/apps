from django.db import models
from datetime import date

class Klient(models.Model):
    nickname = models.CharField(max_length=16)
    team = models.CharField(max_length=32)
    date = models.DateField()
    country = models.CharField(max_length=32)
    region = models.CharField(max_length=8)
    role = models.CharField(max_length=8)
    lolpros = models.CharField(max_length=128)
    leaguepedia = models.CharField(max_length=128)
    contract_expiration = models.DateField()
    buyout = models.CharField(max_length=4)
    ltr = models.ForeignKey("LTR", on_delete=models.CASCADE)

    @property
    def vek(self):
        today = date.today()
        return (
                today.year - self.date.year -
                ((today.month, today.day) < (self.date.month, self.date.day))
        )

class LTR(models.Model):
    region = models.CharField(max_length=8)
    expiration = models.DateTimeField()


def __str__(self):
    return self.jmeno