from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet , ExpensesViewSet
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView , TokenRefreshView

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'expenses',ExpensesViewSet)

urlpatterns =[

# Login: στέλνεις username/password -> παίρνεις access + refresh token (δημιουργούνται ταυτόχρονα)
path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

# Όταν λήξει το access token: στέλνεις το refresh token -> παίρνεις νέο access token (χωρίς ξανά login)
path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
] + router.urls