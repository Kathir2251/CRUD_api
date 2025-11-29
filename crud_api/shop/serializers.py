from rest_framework import serializers
from .models import Category, Item

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name','slug','description','is_active','created_at','updated_at']
        read_only_fields = ["slug", "created_at", "updated_at"]
        # queryset=Category.objects.all()



class ItemSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        slug_field="slug",
        queryset=Category.objects.all()
    )

    class Meta:
        model = Item
        fields = ['name', 'slug', 'price', 'category', 'image' ,'is_active', 'created_at', 'updated_at']
        read_only_fields = ["slug", "created_at", "updated_at"]