from django.shortcuts import render
from models import Product
import csv
from django.db.models import Avg, Sum, Count


def filtering(request):
    products = Product.objects.all()
    cat = request.get('category')
    min_price = request.get('min_price')
    max_price = request.get('max_price')
    stock = request.get('stock')

    if cat:
        products = Product.filter(category__iexact=cat)
    if min_price:
        products = Product.filter(price__lte=min_price)
    if max_price:
        products = Product.filter(price__gte=max_price)
    if stock:
        products = Product.filter(stock=stock)


    total = Product.objects.aggregate(total_products=Count('id'))

    avg_price = Product.objects.aggregate(average_price=Avg('price'))

    total_stock = Product.objects.aggregate(total_stock=Sum('stock'))

    return {
        'total': total,
        'avg_price': avg_price,
        'total_stock': total_stock,
        'products': products,
    }




