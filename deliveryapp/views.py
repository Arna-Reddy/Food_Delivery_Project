from django.shortcuts import render, redirect, get_object_or_404
from deliveryapp.models import *
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'deliveryapp/home.html')

def restaurant_list(request):
    restaurants=Restaurant.objects.all()
    return render(request, 'deliveryapp/restaurants.html', {'restaurants': restaurants})

def menu(request, restaurant_id):
    restaurant=get_object_or_404(Restaurant, id=restaurant_id)
    items=FoodItem.objects.filter(restaurant=restaurant)
    return render(request, 'deliveryapp/menu.html', {'items': items, 'restaurant': restaurant})

@login_required
def add_to_cart(request, item_id):
    food_item = get_object_or_404(FoodItem, id=item_id)

    order, created = Order.objects.get_or_create(
        user=request.user,
        is_ordered=False,
        defaults={'address': 'Not Provided'}
    )

    order_item, created = OrderItem.objects.get_or_create(
        order=order,
        food_item=food_item
    )

    if not created:
        order_item.quantity += 1
    order_item.save()

    return redirect('cart')

@login_required
def cart(request):
    order = Order.objects.filter(user=request.user, is_ordered=False).first()
    return render(request, 'deliveryapp/cart.html', {'order': order})


@login_required
def checkout(request):
    order = Order.objects.filter(user=request.user, is_ordered=False).first()

    if request.method == "POST":
        address = request.POST.get('address')
        order.address = address
        order.is_ordered = True
        order.save()
        return redirect('home')

    return render(request, 'deliveryapp/checkout.html', {'order': order})


from django.contrib.auth.decorators import login_required

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user, is_ordered=True).order_by('-created_at')
    return render(request, 'deliveryapp/order_history.html', {'orders': orders})