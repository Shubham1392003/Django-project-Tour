from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Tour(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="tours")
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=50, null=True, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="tours/")

    def __str__(self):
        return self.name
    

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    persons = models.PositiveIntegerField()
    total_amount = models.PositiveIntegerField(default=0)
    booking_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.tour.name}"

