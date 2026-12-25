from django.db import models

class photos(models.Model):
    title = models.CharField(max_length=100)
    image_url = models.URLField(blank=True)
    likes = models.IntegerField(default=0)

    def __str__(self):
        return self.title