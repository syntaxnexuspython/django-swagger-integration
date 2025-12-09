from rest_framework import generics
from .models import Product, Order
from .serializers import ProductListSerializer, ProductAddUpdateSerializer, OrderAddSerializer, OrderListSerializer
from rest_framework.permissions import IsAuthenticated

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ProductAddUpdateSerializer
        return ProductListSerializer

class ProductRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ProductAddUpdateSerializer
        return ProductListSerializer

class OrderCreateListView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OrderAddSerializer
        return OrderListSerializer
    
    def get_queryset(self):
        if self.request.method == 'GET':
            return Order.objects.filter(user=self.request.user)
        return Order.objects.all()
    
class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderListSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    