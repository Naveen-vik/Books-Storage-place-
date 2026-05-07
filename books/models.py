
from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    pages = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=6,decimal_places=2)
    image = models.ImageField(upload_to='book_images/',blank=True,null=True)
    rating = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)],blank=True,null=True)

    def __str__(self):
        return self.title