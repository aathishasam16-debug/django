from rest_framework.decorators import api_view
from rest_framework.response import Response    
from .models import author
from .serializer import AuthorSerializer
from rest_framework import status

@api_view(['POST'])
def author_create(request):
    serializers = AuthorSerializer(data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response({'message': "data created successfully", 'data': serializers.data}, status=status.HTTP_201_CREATED)
    else:
        return Response({'message':serializers.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def author_fetch(request):
    value = author.objects.all()
    serializers = AuthorSerializer(value, many=True)
    return Response({'message': "data fetched successfully", 'data': serializers.data}, status=status.HTTP_200_OK)

@api_view(['PUT'])
def author_update(request,pk):
    value = author.objects.get(pk=pk)
    serializers = AuthorSerializer(value, data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response({'message': "data updated successfully", 'data': serializers.data}, status=status.HTTP_201_CREATED)
    return Response({'message':serializers.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def author_delete(request,pk):
    value = author.objects.get(pk=pk)
    value.delete()
    return Response({'message': "data deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def author_get(request,pk):
    value = author.objects.get(pk=pk)
    result = AuthorSerializer(value)
    return Response({'message': "data fetched successfully", 'data': result.data}, status=status.HTTP_200_OK)