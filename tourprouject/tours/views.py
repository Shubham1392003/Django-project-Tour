from django.shortcuts import render, get_object_or_404, redirect
from .models import Category ,Tour ,Booking
from .forms import BookingForm

# Create your views here.

def homePage(request):
    tours = Tour.objects.all()
    return render(request, "home.html", {"tours": tours})


def cartPage(request):
    cart = request.session.get("cart", [])
    tours = Tour.objects.filter(id__in=cart)

    bookings = []
    if request.user.is_authenticated:
        bookings = Booking.objects.filter(user=request.user)

    return render(request, "cart.html", {
        "tours": tours,
        "bookings": bookings
    })




def tourDetail(request, id):
    tour = get_object_or_404(Tour, id=id)

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.tour = tour
            booking.user = request.user if request.user.is_authenticated else None

            # 🔥 PRICE CALCULATION
            booking.total_amount = tour.price * booking.persons

            booking.save()
            return redirect("payment", id=tour.id)
    else:
        form = BookingForm()

    return render(request, "detail.html", {
        "tour": tour,
        "form": form
    })




def categoryPage(request, id):
    category = get_object_or_404(Category, id=id)
    tours = Tour.objects.filter(category=category)
    return render(request, "category.html", {
        "category": category,
        "tours": tours
    })



def removeFromCart(request, id):
    cart = request.session.get("cart", [])

    if id in cart:
        cart.remove(id)

    request.session["cart"] = cart
    return redirect("cart")



def bookingSuccess(request):
    return render(request, "booking_success.html")



def paymentPage(request, id):
    tour = get_object_or_404(Tour, id=id)
    booking = Booking.objects.filter(tour=tour).last()

    return render(request, "payment.html", {
        "tour": tour,
        "booking": booking
    })


def addToCart(request, id):
    cart = request.session.get("cart", [])
    if id not in cart:
        cart.append(id)
    request.session["cart"] = cart
    return redirect("cart")