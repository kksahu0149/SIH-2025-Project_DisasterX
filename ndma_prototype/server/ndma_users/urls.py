# from django.urls import path
# from .views import register_view, login_view, profile_view
# from .views import login_user

# urlpatterns = [
#     path('register/', register_view, name='ndma_register'),
#     path('login/', login_view, name='ndma_login'),
#     path('profile/', profile_view, name='ndma_profile'),
#      path("login/", login_user , name="login"),
# ]


# ndma_users/urls.py

from django.urls import path
from .views import register_view, login_view, profile_view

urlpatterns = [
    path('register/', register_view, name='ndma_register'),
    path('login/', login_view, name='ndma_login'),  # only this
    path('profile/', profile_view, name='ndma_profile'),
]
