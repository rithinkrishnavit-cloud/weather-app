from django.db import models

# Create your models here.
from django.db import models
from django.utils import timezone


class City(models.Model):
    name = models.CharField(max_length=100, unique=True)
    is_saved = models.BooleanField(default=False)
    last_searched = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-last_searched"]
        verbose_name_plural = "cities"

    def __str__(self):
        return self.name
