# expenses/tests.py
# Automated tests: the computer checks the API for us.
# Run them with:  python manage.py test
# Django creates a TEMPORARY empty database, runs every test_... method,
# then deletes it. Your real data is never touched.
 
from django.contrib.auth.models import User  # Django's built-in user model
from rest_framework.test import APITestCase  # DRF test class; gives us self.client (a fake browser/Swagger)
 
from .models import Category, Expenses  # our models, to create test data
 
 
class ExpensesAPITests(APITestCase):  # a group of tests; each method starting with test_ is one test
 
    URL = '/expenses/expenses/'  # the endpoint we test, written once so a typo is fixed in one place
 
    def setUp(self):  # runs BEFORE EVERY test, so each test starts with the same clean data
        # Two users, so we can check that they cannot see each other's expenses.
        self.pantelis = User.objects.create_user(username='pantelis', password='12345321')  # user 1
        self.makis = User.objects.create_user(username='makis', password='makismakis')  # user 2
 
        self.category = Category.objects.create(name='fuel')  # one shared category
 
        Expenses.objects.create(user=self.pantelis, category=self.category,  # 1 expense for pantelis
                                title='samsung phone', amount=130, date='2026-12-16')
        Expenses.objects.create(user=self.makis, category=self.category,  # 1 expense for makis
                                title='αμόλυβδη', amount=30, date='2026-12-16')
 
    def test_without_login_returns_401(self):  # test 1: no token -> no access
        response = self.client.get(self.URL)  # GET the list WITHOUT logging in
        self.assertEqual(response.status_code, 401)  # we expect 401 Unauthorized
 
    def test_user_sees_only_own_expenses(self):  # test 2: makis sees only his own
        self.client.force_authenticate(user=self.makis)  # "pretend makis is logged in" (skips the JWT, tests only)
        response = self.client.get(self.URL)  # GET the list as makis
 
        self.assertEqual(response.status_code, 200)  # 200 OK
        self.assertEqual(response.data['count'], 1)  # pagination: "count" = total items -> only 1 (his)
        self.assertEqual(response.data['results'][0]['title'], 'αμόλυβδη')  # the first (and only) item is his
 
    def test_create_sets_user_from_token(self):  # test 3: POST takes the user from the token
        self.client.force_authenticate(user=self.pantelis)  # pretend pantelis is logged in
        response = self.client.post(self.URL, {  # send a POST with this body
            'category_name': 'fuel',  # category by name (SlugRelatedField)
            'title': 'test expense',  # title of the new expense
            'amount': 50,  # amount
            'date': '2026-12-16',  # date
        }, format='json')  # send the body as JSON, like Swagger does
 
        self.assertEqual(response.status_code, 201)  # 201 Created
        self.assertEqual(response.data['user_username'], 'pantelis')  # owner came from the token, not the body
 
        # NEW: pantelis had 1 expense, after ONE POST he must have exactly 2.
        # This catches the old bug where save() ran twice and created 2 expenses.
        self.assertEqual(Expenses.objects.filter(user=self.pantelis).count(), 2)
 