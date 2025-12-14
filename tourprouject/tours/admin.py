from django.contrib import admin

# Register your models here.
from .models import Category, Tour ,Booking

admin.site.register(Category)
admin.site.register(Tour)
admin.site.register(Booking)
