# expenses/serializers.py
# Serializers = "translators" between Python objects and JSON.
# GET:  database object -> JSON (for the response)
# POST: JSON from the client -> checked data -> database object
 
from rest_framework import serializers  # DRF's serializer classes and field types
 
from .models import Category, Expenses  # the models we translate
 
 
class CategorySerializer(serializers.ModelSerializer):  # ModelSerializer builds fields from the model automatically
    class Meta:  # settings of this serializer
        model = Category  # which model it translates
        fields = ['id', 'name', 'created_at']  # which fields appear in the JSON
 
 
class ExpensesSerializer(serializers.ModelSerializer):  # translator for one expense
    # Rule: names are for READING, ids are for WRITING (except category_name, see below).
 
    expense_id = serializers.IntegerField(source='id', read_only=True)  # show the model's "id" as "expense_id", read only
 
    user_username = serializers.CharField(source='user.username', read_only=True)  # go into user -> take username, read only
    # A dotted source ("user.username") MUST be read_only, DRF cannot write into another table.
 
    category_id = serializers.IntegerField(source='category.id', read_only=True)  # go into category -> take id, read only
 
    category_name = serializers.SlugRelatedField(  # read AND write the category by its NAME
        source='category',  # the model field it fills: the "category" ForeignKey
        slug_field='name',  # the Category column used to find it: name (unique)
        queryset=Category.objects.all(),  # where to search for that name
    )  # unknown name -> 400 "Object with name=... does not exist."
 
    class Meta:  # settings of this serializer
        model = Expenses  # which model it translates
        fields = [  # which fields appear in the JSON, in this order
            'expense_id',  # the expense id (read only)
            'user', 'user_username',  # owner: id + username (both read only)
            'category_id', 'category_name',  # category: id (read only) + name (read/write)
            'title', 'amount', 'date', 'notes',  # normal fields the client sends
            'created_at',  # set automatically when the row is created (read only)
        ]
        read_only_fields = ['user']  # the client never sends "user"; the view sets it from the token
 