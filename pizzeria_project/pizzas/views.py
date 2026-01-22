from django.shortcuts import render, get_object_or_404
from .models import Pizza

def index(request):
    return render(request, 'pizzas/index.html')

def pizzas(request):
    pizzas = Pizza.objects.all()
    return render(request, 'pizzas/pizzas.html', {'pizzas': pizzas})

def pizza(request, pizza_id):
    pizza = get_object_or_404(Pizza, id=pizza_id)
    toppings = pizza.topping_set.all()
    return render(request, 'pizzas/pizza.html', {'pizza': pizza, 'toppings': toppings})



