from rest_framework.views import APIView
from rest_framework.response import Response
from .utils import custom_response
from rest_framework import status
from django.core.paginator import Paginator
from django.utils.dateparse import parse_date
from .models import Category, Item
from .serializers import CategorySerializer, ItemSerializer


#Category API

class CategoryListCreateAPIView(APIView):
    def get(self, request):
        search = request.GET.get("search")
        is_active = request.GET.get("is_active")
        from_date = request.GET.get("from_date")
        to_date = request.GET.get("to_date")

        categories = Category.objects.all()
        print(search)
        print(is_active)

        # filters
        if search:
            categories = categories.filter(name__icontains=search)
            
        if is_active in ["true", "false"]:
            categories = categories.filter(is_active=(is_active == "true"))
        if from_date:
            categories = categories.filter(created_at__gte=parse_date(from_date))
        if to_date:
            categories = categories.filter(created_at__lte=parse_date(to_date))

        # pagination
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 10))
        paginator = Paginator(categories, page_size)
        page_obj = paginator.get_page(page)

        serializer = CategorySerializer(page_obj, many=True)
        return Response({
            "count": paginator.count,
            "current_page": page,
            "total_pages": paginator.num_pages,
            "results": serializer.data
        })

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return custom_response(
                success=True,
                data=serializer.data,
                error_message="Category created successfully",
                status_code=201
            )
        return Response(serializer.errors, status=400,)


class CategoryDetailAPIView(APIView):
    def get(self, request, slug):
        try:
            category = Category.objects.get(slug=slug)
        except Category.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    def put(self, request, slug):
        try:
            category = Category.objects.get(slug=slug)
        except Category.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        serializer = CategorySerializer(category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "error_message": "Category updated successfully",
                "data": serializer.data
            }, status=200)
        return Response(serializer.errors, status=400)

    def delete(self, request, slug):
        try:
            category = Category.objects.get(slug=slug)
        except Category.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        category.delete()
        return Response({"message": "Category deleted successfully"}, status=200)



# Item API

class ItemListCreateAPIView(APIView):
    def get(self, request):
        search = request.GET.get("search")
        category_slug = request.GET.get("category")
        is_active = request.GET.get("is_active")
        from_date = request.GET.get("from_date")
        to_date = request.GET.get("to_date")

        items = Item.objects.all()

        # filters
        if search:
            items = items.filter(name__icontains=search)
        if category_slug:
            items = items.filter(category__slug=category_slug)
        if is_active in ["true", "false"]:
            items = items.filter(is_active=(is_active == "true"))
        if from_date:
            items = items.filter(created_at__gte=parse_date(from_date))
        if to_date:
            items = items.filter(created_at__lte=parse_date(to_date))

        # pagination
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 10))
        paginator = Paginator(items, page_size)
        page_obj = paginator.get_page(page)

        serializer = ItemSerializer(page_obj, many=True)
        return Response({
            "count": paginator.count,
            "current_page": page,
            "total_pages": paginator.num_pages,
            "Message":"success",
            "status":"200",
            "results": serializer.data,
            
        })

    def post(self, request):
        serializer = ItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "error_message": "Item created successfully",
                "data": serializer.data
            }, status=201)
        return Response({
            "success": False,
            "error_message": serializer.errors
        }, status=400)


class ItemDetailAPIView(APIView):
    def get(self, request, slug):
        try:
            item = Item.objects.get(slug=slug)
        except Item.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        serializer = ItemSerializer(item)
        return Response(serializer.data)

    def put(self, request, slug):
        try:
            item = Item.objects.get(slug=slug)
        except Item.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        serializer = ItemSerializer(item, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "error_message": "Item updated successfully",
                "data": serializer.data
            }, status=200)
        return Response(serializer.errors, status=400)

    def delete(self, request, slug):
        try:
            item = Item.objects.get(slug=slug)
        except Item.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        item.delete()
        return Response({"message": "Item deleted successfully"}, status=200)