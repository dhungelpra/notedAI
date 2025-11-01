# users/urls.py
from django.urls import path
from .application.UserController import Users

urlpatterns = [
    #path('', get_users),  # maps /api/users/ → get_users()
    path('Users/getuser',Users.as_view(),name="user"),
    path('Users/get2',Users.as_view(),name="user")
]