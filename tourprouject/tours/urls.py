from django.urls import path
from . import views

urlpatterns = [
    path('', views.homePage, name='home'),
    path('cart/', views.cartPage, name='cart'),
    path('tour/<int:id>/', views.tourDetail, name='tourDetail'),
    path('category/<int:id>/', views.categoryPage, name='category'),
    path('remove/<int:id>/', views.removeFromCart, name='remove'),
    path("booking-success/", views.bookingSuccess, name="booking_success"),
    path("payment/<int:id>/", views.paymentPage, name="payment"),
    path("add-to-cart/<int:id>/", views.addToCart, name="add_to_cart"),
]
