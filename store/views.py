from django.shortcuts import render
from .models import Product

def product_list(request):
    products = Product.objects.all()  # fetch all products from DB
    return render(request, 'store/product_list.html', {'products': products})
