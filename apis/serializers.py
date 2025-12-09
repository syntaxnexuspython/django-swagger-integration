from .models import Product, Order
from django.contrib.auth.models import User
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class ProductAddUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        exclude = ['created_at', 'updated_at', 'created_by', 'updated_by']
    
    def create(self, validated_data):
        request = self.context.get('request')
        if request and hasattr(request, "user") and request.user.is_authenticated:
            validated_data['created_by'] = request.user
            validated_data['updated_by'] = request.user
        return super().create(validated_data)

    def update(self, instance, validated_data):
        request = self.context.get('request')
        if request and hasattr(request, "user") and request.user.is_authenticated:
            validated_data['updated_by'] = request.user
        return super().update(instance, validated_data) 
    

class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class OrderAddSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        exclude = ['created_at', 'user']
    
    def create(self, validated_data):
        request = self.context.get('request')
        if request and hasattr(request, "user") and request.user.is_authenticated:
            validated_data['user'] = request.user
        return super().create(validated_data)


class OrderListSerializer(serializers.ModelSerializer):
    product = ProductListSerializer()
    user = UserSerializer() 
    class Meta:
        model = Order
        fields = '__all__'