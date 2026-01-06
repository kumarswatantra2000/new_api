from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
# ITEMS CRUD (MASTER PATTERN)
@api_view(['GET', 'POST'])
def items_list_create(request):
    if request.method == 'GET':
        items = Items.objects.all()
        serializer = ItemsSerializer(items, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ItemsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# GET (Single) + PUT + DELETE
@api_view(['GET', 'PUT', 'DELETE'])
def items_detail(request, pk):
    try:
        item = Items.objects.get(pk=pk)
    except Items.DoesNotExist:
        return Response({'error': 'Item not found'}, status=404)

    if request.method == 'GET':
        serializer = ItemsSerializer(item)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = ItemsSerializer(item, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':
        item.delete()
        return Response(status=204)

# ORDER CRUD
@api_view(['GET', 'POST'])
def order_list_create(request):
    if request.method == 'GET':
        data = order.objects.all()
        serializer = OrderSerializer(data, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(['GET', 'PUT', 'DELETE'])
def order_detail(request, pk):
    try:
        obj = order.objects.get(pk=pk)
    except order.DoesNotExist:
        return Response({'error': 'Order not found'}, status=404)

    if request.method == 'GET':
        return Response(OrderSerializer(obj).data)

    elif request.method == 'PUT':
        serializer = OrderSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':
        obj.delete()
        return Response(status=204)


# CUSTOMER CRUD
@api_view(['GET', 'POST'])
def customer_list_create(request):
    if request.method == 'GET':
        data = Customer.objects.all()
        return Response(CustomerSerializer(data, many=True).data)

    elif request.method == 'POST':
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(['GET', 'PUT', 'DELETE'])
def customer_detail(request, pk):
    try:
        obj = Customer.objects.get(pk=pk)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=404)

    if request.method == 'GET':
        return Response(CustomerSerializer(obj).data)

    elif request.method == 'PUT':
        serializer = CustomerSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':
        obj.delete()
        return Response(status=204)
# REVIEW CRUD (Example for ForeignKey)
@api_view(['GET', 'POST'])
def review_list_create(request):
    if request.method == 'GET':
        data = Review.objects.all()
        return Response(ReviewSerializer(data, many=True).data)

    elif request.method == 'POST':
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

# payment curd
@api_view(['GET', 'POST'])
def inventory_list_create(request):
    if request.method == 'GET':
        return Response(InventorySerializer(Inventory.objects.all(), many=True).data)

    elif request.method == 'POST':
        serializer = InventorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

