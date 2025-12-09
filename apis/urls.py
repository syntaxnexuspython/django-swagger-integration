from django.urls import path
from .views import ProductListCreateView, ProductRetrieveUpdateDestroyView, OrderCreateListView, OrderDetailView

urlpatterns = [
    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductRetrieveUpdateDestroyView.as_view(), name='product-retrieve-update-destroy'),
    path('orders/', OrderCreateListView.as_view(), name='order-create-list'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
]