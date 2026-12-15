from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=50 , unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Expenses(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    category = models.ForeignKey(Category , on_delete=models.PROTECT)
    title = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10 , decimal_places=2)
    notes = models.TextField(blank= True)
    created_at = models.DateTimeField (auto_now_add=True)
    date = models.DateField(default=timezone.localdate)
    class Meta: verbose_name_plural = "Expenses"

    def __str__(self):
        return (f"The total amount is {self.title} : {self.amount} for the user {self.user.username} ")


# Create your models here.
