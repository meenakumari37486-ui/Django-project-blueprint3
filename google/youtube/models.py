from django.db import models

class Video(models.Model):
    title = models.CharField(max_length=200)
    video = models.FileField(upload_to='videos/', blank=True, null=True)
    views = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title