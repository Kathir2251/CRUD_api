from django.urls import path
from .views import CategoryListCreateAPIView, CategoryDetailAPIView, ItemListCreateAPIView, ItemDetailAPIView

urlpatterns = [
    
    path("api/categories/", CategoryListCreateAPIView.as_view(), name="category-list-create"),
    path("api/categories/<slug:slug>/", CategoryDetailAPIView.as_view(), name="category-detail"),
    path("api/items/", ItemListCreateAPIView.as_view(), name="item-list-create"),   # POST & GET list
    path("api/items/<slug:slug>/", ItemDetailAPIView.as_view(), name="item-detail"), # GET, PUT, DELETE detail
]