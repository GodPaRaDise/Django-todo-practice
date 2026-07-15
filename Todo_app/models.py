from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Todo(models.Model):
    author = models.ForeignKey(User, on_delete = models.CASCADE)
    title = models.CharField(max_length = 30, default = "Title")
    descriptions = models.TextField(blank = False)
    status = models.BooleanField(null = False)

    def __str__(self):
        return f"{self.title} {self.descriptions[:10]}"