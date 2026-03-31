from django.contrib import admin

from app1.models import Recipe,Review

# Register your models here.

admin.site.register(Recipe)
admin.site.register(Review)