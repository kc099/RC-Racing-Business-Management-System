from django.urls import path
from .views import (
    UserRegistrationView,
    UserLoginView,
    UserLogoutView,
    UserProfileView,
    WalletView,
    WalletTransactionView
)

app_name = 'users'

urlpatterns = [
    # Authentication endpoints
    path('auth/register/', UserRegistrationView.as_view(), name='register'),
    path('auth/login/', UserLoginView.as_view(), name='login'),
    path('auth/logout/', UserLogoutView.as_view(), name='logout'),
    path('auth/profile/', UserProfileView.as_view(), name='profile'),

    # Wallet endpoints
    path('wallet/', WalletView.as_view(), name='wallet'),
    path('wallet/transaction/', WalletTransactionView.as_view(), name='wallet-transaction'),
]
