from rest_framework import serializers
from .models import Category, Product, Order

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Product
        fields = ['id', 'name', 'category', 'category_name', 'quantity']

class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')
    staff_username = serializers.ReadOnlyField(source='staff.username')

    class Meta:
        model = Order
        fields = ['id', 'product', 'product_name', 'staff', 'staff_username', 'order_quantity', 'date']
        read_only_fields = ['staff']
