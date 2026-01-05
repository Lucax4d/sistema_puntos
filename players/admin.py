from django.contrib import admin
from .models import Player

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('tag', 'name', 'team', 'is_active', 'created_at')
    search_fields = ('tag', 'name', 'team')
