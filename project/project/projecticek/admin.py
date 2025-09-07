from django.contrib import admin

from django.contrib import admin
from .models import Klient, LTR

@admin.register(Klient)
class KlientAdmin(admin.ModelAdmin):
    list_display = ("nickname", "team", "country", "region", "role", "date")
    search_fields = ("nickname", "team", "country")
    list_filter = ("region", "role", "team")

@admin.register(LTR)
class LTRAdmin(admin.ModelAdmin):
    list_display = ("region", "expiration")