from django.contrib import admin
from .models import PointsTransaction



@admin.register(PointsTransaction)
class PointsTransactionAdmin(admin.ModelAdmin):
    list_display = ('player', 'type', 'amount', 'reason', 'created_at')
    list_filter = ('type', 'created_at')
    search_fields = ('player__tag', 'reason')
