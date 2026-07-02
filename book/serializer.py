from rest_framework import serializers
from .models import Book
from author.serializer import AuthorSerializer

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class AuthorBook(serializers.ModelSerializer):
    author=AuthorSerializer(read_only=True)
    class Meta:
        model=Book
        fields='__all__'