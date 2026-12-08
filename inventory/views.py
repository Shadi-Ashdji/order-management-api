from django.shortcuts import render
from .models import Product
from .serializers import ProductSerializer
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
    
