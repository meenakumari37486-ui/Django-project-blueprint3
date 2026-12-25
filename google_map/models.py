from django.db import models

class Map(models.Model):
    title = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    map_url = models.URLField(blank=True)

    def __str__(self):
        return self.title