from rest_framework import serializers
from .models import Product,ProductLog



class ProductSerializer(serializers.ModelSerializer):
    confirm_price = serializers.DecimalField(max_digits=6, decimal_places=2, write_only=True)
    class Meta:
        model = Product
        fields = ["id","product_name","in_stock","user","product_desc"]
        read_only_fields = ["id"]

    def validate(self, data):
        if 'confirm_price' in data and data['price'] != data['confirm_price']:
            raise serializers.ValidationError('price and confirm price does not match')
        return data
    

class ProductLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductLog
        fields = ["id","message","created_at"]
        read_only_fields = ["id","created_at"]