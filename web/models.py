from django.db import models

class Airport(models.Model):
    airport_code = models.CharField(max_length=10)
    position = models.IntegerField()   # route order (1,2,3...)
    duration = models.IntegerField()   # time added from backend

    def __str__(self):
        return self.airport_code
