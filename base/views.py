from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.viewsets import ModelViewSet,GenericViewSet
from .models import Product,Rating,ProductType
from .serializers import ProductSerializer,ProductTypeserializer,RatingSerializer
from rest_framework.response import Response


# Create your views here.

class ProductApiView(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class=ProductSerializer

class ProductTypeApiView((GenericViewSet)):
    queryset = ProductType.objects.all()
    serializer_class = ProductTypeserializer

    def list(self,request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset,many=True)
        return Response (serializer.data)

    def create(self,request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        else:
            return Response(serializer.errors)

    def retrieve(self,request,pk=None):
        product_type = self.get_object()
        serializer = self.get_serializer(product_type)
        return Response(serializer.data)

    def update(self,request,pk=None):
        product_type = self.get_object()
        serializer = self.get_serializer(product_type,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def destroy(self,request,pk=None):
        product_type = self.get_object()
        product_type.delete()
        return Response({"message": "Product type deleted successfully!"})


class RatingApiView(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer

    def list(self,request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset,many=True)
        return Response(serializer.data)

    def create(self,request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def retrieve(self,request,pk=None):
        rating = self.get_object()
        serializer = self.get_serializer(rating)
        return Response(serializer.data)

    def update(self,request,pk=None):
        rating = self.get_object()
        serializer = self.get_serializer(rating,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)

    def destroy(self,request,pk=None):
        rating = self.get_object()
        rating.delete()
        return Response({"message":"Rating deleted successfully!"})


