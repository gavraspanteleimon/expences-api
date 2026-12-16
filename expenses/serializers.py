from rest_framework import serializers
from .models import Category , Expenses
from django.contrib.auth.models import User

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category 
        fields = ['id' , 'name' , 'created_at'] #periexomeno pou tha epistrefei to API gia katigories

class ExpensesSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True) 
    # gia na diabazei to username tou xristi pou exei dimiourgisei tin katigoria

    category_name = serializers.SlugRelatedField(source='category', slug_field='name', queryset=Category.objects.all())
    # gia na diabazei to name tou category pou exei dimiourgisei o xristis

    expense_id = serializers.IntegerField(source='id', read_only=True) 
    # gia na diabazei to id tou expense pou exei dimiourgisei o xristis

    category_id = serializers.IntegerField(source='category.id', read_only=True)
    # gia na diabazei to id tou category pou exei dimiourgisei o xristis

    class Meta:
        model = Expenses
        fields = ['expense_id',
          'user', 'user_username',          # χρήστης: id + όνομα
          'category_id', 'category_name',      # κατηγορία: id + όνομα
          'title', 'amount', 'date', 'notes', 'created_at']
        read_only_fields = ['user']  # Ο χρήστης και η ημερομηνία δημιουργίας είναι μόνο για ανάγνωση