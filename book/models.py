from django.db import models
from author.models import author
# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=100)
    category= models.CharField(max_length=100)
    published_date = models.DateField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    author=models.ForeignKey(author, on_delete=models.CASCADE, related_name='books')

    def __str__(self):
        return self.title