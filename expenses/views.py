from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework import viewsets
from .models import Category , Expenses
from .serializers import CategorySerializer , ExpensesSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated 

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ExpensesViewSet(viewsets.ModelViewSet):
    queryset = Expenses.objects.all()
    serializer_class = ExpensesSerializer
    permission_classes = [IsAuthenticated]  # Require authentication for all actions

    def perform_Create(self,serializer):
        serializer.save(user = self.request.user)

 

# Create your views here.
