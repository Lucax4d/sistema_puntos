from django.db import models


class PointsTransaction(models.Model):
    player = models.ForeignKey(
        "players.Player",
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    POINT_TYPE = (
        ('ADD', 'Puntos Sumados'),
        ('REMOVE', 'Puntos Restados'),
    )

    type = models.CharField(max_length=10, choices=POINT_TYPE)
    amount = models.IntegerField()
    reason = models.CharField(max_length=150, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player.tag} - {self.type} {self.amount}"
