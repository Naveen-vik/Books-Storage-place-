from rest_framework.viewsets import ModelViewSet
from books.models import Book
from .serializers import BookSerializer
from rest_framework.permissions import IsAuthenticated
class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]