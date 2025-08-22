from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Products
from .serializers import ProductSerializer
from rest_framework.response import Response
from django.db import connection
import pprint
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from django.shortcuts import get_object_or_404


# GET all products OR CREATE new product
@swagger_auto_schema(
    method='get',
    operation_description="Retrieve all products",
    responses={200: ProductSerializer(many=True)}
)
@swagger_auto_schema(
    method='post',
    operation_description="Create a new product",
    request_body=ProductSerializer,
    responses={201: ProductSerializer}
)




@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        #product = Products.objects.first() #ORM -> CODE
        product = Products.objects.all() #ORM -> CODE
        


        serializer = ProductSerializer(
            product,
            many = 'True'
        )
        pprint.pprint(connection.queries)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = ProductSerializer(
            data = request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


# GET single product, UPDATE, DELETE
@swagger_auto_schema(
    method='get',
    operation_description="Retrieve a product by ID",
    responses={200: ProductSerializer}
)
@swagger_auto_schema(
    method='put',
    operation_description="Update an existing product",
    request_body=ProductSerializer,
    responses={200: ProductSerializer}
)
@swagger_auto_schema(
    method='delete',
    operation_description="Delete a product by ID",
    responses={204: "No content"}
)

@api_view(['GET', 'PUT', 'DELETE'])
def product_detail(request,pk):
    product = get_object_or_404(Products, pk = pk)
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(
            serializer.data
        )
    elif request.method == 'PUT':
        serializer = ProductSerializer(
            product, data = request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)    
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)