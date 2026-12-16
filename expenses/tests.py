# expenses/tests.py
"""
Automated tests for the expenses API.
 
Run with:  python manage.py test
Django creates a temporary test database, runs every test_* method,
and deletes the database at the end. Real data is never touched.
"""
 
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
 
from .models import Category, Expenses
 
 
class ExpensesAPITests(APITestCase):
    """Tests for /expenses/expenses/ (auth, own data only, create)."""
 
    URL = '/expenses/expenses/'  # one place for the URL, so a typo is fixed once
 
    def setUp(self):
        """Runs BEFORE EVERY test, so each test starts with the same clean data."""
        # Two users, so we can check that they cannot see each other's data.
        self.pantelis = User.objects.create_user(username='pantelis', password='12345321')
        self.makis = User.objects.create_user(username='makis', password='makismakis')
 
        # One shared category.
        self.category = Category.objects.create(name='fuel')
 
        # One expense for each user.
        Expenses.objects.create(user=self.pantelis, category=self.category,
                                title='samsung phone', amount=130, date='2026-12-16')
        Expenses.objects.create(user=self.makis, category=self.category,
                                title='αμόλυβδη', amount=30, date='2026-12-16')
 
    def test_without_login_returns_401(self):
        """No token -> 401 Unauthorized."""
        response = self.client.get(self.URL)
        self.assertEqual(response.status_code, 401)
 
    def test_user_sees_only_own_expenses(self):
        """makis has 1 expense and must see only that one (get_queryset)."""
        # force_authenticate = "act as if this user is logged in" (tests only).
        self.client.force_authenticate(user=self.makis)
        response = self.client.get(self.URL)
 
        self.assertEqual(response.status_code, 200)
        # Pagination is on, so the list is inside "results" and "count" is the total.
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['title'], 'αμόλυβδη')
 
    def test_create_sets_user_from_token(self):
        """POST creates exactly ONE expense, owned by the logged-in user."""
        self.client.force_authenticate(user=self.pantelis)
        response = self.client.post(self.URL, {
            'category_name': 'fuel',   # category by name (SlugRelatedField)
            'title': 'test expense',
            'amount': 50,
            'date': '2026-12-16',
        }, format='json')              # send the body as JSON, like Swagger
 
        self.assertEqual(response.status_code, 201)  # 201 Created
        self.assertEqual(response.data['user_username'], 'pantelis')
 
        # NEW: pantelis had 1 expense, after one POST he must have exactly 2.
        # This check catches the "save() called twice" bug.
        self.assertEqual(Expenses.objects.filter(user=self.pantelis).count(), 2)
 