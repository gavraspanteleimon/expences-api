from django.contrib import admin
from .models import Category , Expenses

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name' ,  'created_at')
    search_fields = ('name' , 'user__username')

@admin.register(Expenses)
class ExpensesAdmin(admin.ModelAdmin):
    list_display = ('title' , 'amount' , 'category' , 'user' , 'date' , 'created_at')
    search_fields = ('title' , 'user__username' , 'category__name') 


# Register your models here.
