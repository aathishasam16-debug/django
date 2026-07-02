from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializer import BookSerializer,AuthorBook
from rest_framework import status
from author.models import author
from django.db.models import Count

@api_view(['POST'])
def book_create(request):
    serializers = BookSerializer(data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response({'message': "data created successfully", 'data': serializers.data}, status=status.HTTP_201_CREATED)
    else:
        return Response({'message':serializers.errors}, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['PUT'])
def book_update(request,pk):
    value = Book.objects.get(pk=pk)
    serializers = BookSerializer(value, data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response({'message': "data updated successfully", 'data': serializers.data}, status=status.HTTP_201_CREATED)
    return Response({'message':serializers.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def book_delete(request,pk):
    value = Book.objects.get(pk=pk)
    value.delete()
    return Response({'message': "data deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def book_get(request,pk):
    value = Book.objects.get(pk=pk)
    result = BookSerializer(value)
    return Response({'message': "data fetched successfully", 'data': result.data}, status=status.HTTP_200_OK)

@api_view(['GET'])
def book_price(request): 
    value = Book.objects.all()
    if value:
        value=value.filter(price__gt=1000)
    serializers = BookSerializer(value, many=True)
    return Response({'message': "data fetched successfully", 'data': serializers.data}, status=status.HTTP_200_OK)

@api_view(['GET'])
def book_data(request):
    value=Book.objects.all()
    if value:
        value=value.filter(published_date__year=2023)
    serializers=BookSerializer(value,many=True)
    return Response({'message': "data fetched successfully", 'data': serializers.data}, status=status.HTTP_200_OK)

@api_view(['GET'])
def book_fetch(request):
    value=Book.objects.all()
    serializers=AuthorBook(value,many=True)
    return Response({'message': "data fetched successfully", 'data': serializers.data}, status=status.HTTP_200_OK)  


@api_view(['GET'])
def book_tittle(request):
    value = Book.objects.all()
    if value:
        value=value.filter(title__icontains='python')
    serializers = BookSerializer(value, many=True)
    return Response({'message': "data fetched successfully", 'data': serializers.data}, status=status.HTTP_200_OK)

@api_view(['GET'])
def book_name_count(request):
    value=author.objects.annotate(book_count=Count('books'))
    data=[
        {
            'author_name':author.name,
            'book_count':author.book_count
        }
        for author in value
    ]
    return Response({'message':'data fetched successfully','data':data},status=status.HTTP_200_OK)

