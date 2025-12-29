from django.urls import path
from .views import login_user     # <-- universal login
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # Universal login for NDMA, SDMA, ATI, NGO, Trainer
    path("login/", login_user, name="login_user"),

    # JWT refresh
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
