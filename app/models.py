from django.db import models

# Create your models here.
class app(models.Model):
    book_name_id = models.IntegerField(unique=True)
    book_name = models.CharField(max_length=200)
    author = models.CharField(max_length=100)

    def __str__(self):
        return self.book_name
