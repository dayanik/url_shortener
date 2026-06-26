from django.db import models
from .utils import generate_code


class ShortURL(models.Model):
    original_url = models.URLField()
    code = models.CharField(max_length=10, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    clicks = models.PositiveIntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} -> {self.original_url}"
