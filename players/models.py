from django.db import models


class Player(models.Model):
    name = models.CharField(max_length=100)
    tag = models.CharField(max_length=50, unique=True)
    team = models.CharField(max_length=100, blank=True, null=True)
    startgg_id = models.CharField(max_length=100, blank=True, null=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tag} - {self.name}"
