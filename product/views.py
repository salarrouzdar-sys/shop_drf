from django.shortcuts import render
from rest_framework import viewsets
from .models import Brand, Product, Category
from .serializer import BrandSerializer, CategorySerializer, ProductSerializer
from rest_framework.response import Response

# Create your views here.

class BrandView(viewsets.ViewSet):
    
    queryset = Brand.objects.all()
    
    def list(self, request):
        serializer_data = BrandSerializer(self.queryset, many= True)
        return Response(serializer_data.data)
    

class ProductView():
    
    queryset = Product.objects.all()
    
    def list(self, request):
        serializer_data = ProductSerializer(self.queryset, many= True)
        return Response(serializer_data.data)



class CategoryView():
    
    queryset = Category.objects.all()
    
    def list(self, request):
        serializer_data = CategorySerializer(self.queryset, many= True)
        return Response(serializer_data.data)