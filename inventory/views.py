from django.shortcuts import render
from .models import Product, Customer
from .serializers import ProductSerializer, CustomerSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["GET", "POST"])
def product_list(request):
    if request.method == "GET":
        products= Product.objects.all()
        serializer = ProductSerializer(products, many = True)
        return Response(serializer.data)
    
    if request.method == "POST":
        serializer = ProductSerializer(data = request.data)
        serializer.is_valid(raise_exception = True)
        serializer.save()
        return Response (serializer.data, status = 201)

@api_view(["GET", "POST"])
def customer_list(request):
    if request.method == "GET":
            customer= Customer.objects.all()
            serializer = CustomerSerializer(customer, many = True)
            return Response(serializer.data)
    
    if request.method == "POST":
        serializer = CustomerSerializer(data = request.data)
        serializer.is_valid(raise_exception = True)
        serializer.save()
        return Response (serializer.data, status = 201)
