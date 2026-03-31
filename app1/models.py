from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    ingredients = models.TextField()
    instructions = models.TextField()
    image = models.ImageField(upload_to='recipes')
    cuisine =models.CharField(max_length=200)
    mealType = models.CharField(max_length=200)


    def __str__(self):
        return self.name

class Review(models.Model):
    recipe = models.ForeignKey(Recipe,on_delete=models.CASCADE,related_name='reviews')
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    rating = models.IntegerField()
    comments = models.TextField()

    def __str__(self):
        return self.user.username