from rest_framework import serializers
from .models import Product,ProductType,Rating

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class ProductTypeserializer(serializers.ModelSerializer):
    class Meta:
        model = ProductType
        fields = '__all__'

class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'