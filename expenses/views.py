from django.shortcuts import render
from rest_framework import viewsets
from .models import Category , Expenses
from .serializers import CategorySerializer , ExpensesSerializer
from rest_framework.permissions import AllowAny 

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ExpensesViewSet(viewsets.ModelViewSet):
    queryset = Expenses.objects.all()
    serializer_class = ExpensesSerializer
 

# Create your views here.
