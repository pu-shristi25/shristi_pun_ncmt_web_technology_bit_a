
from django.db import models


class Note(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    class_level = models.CharField(max_length=50)
    chapter = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="notes/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
