from django.urls import path, include

from . import views

urlpatterns = [
    path('hello', views.hello, name='hello'),
    path('complaint/', views.create_complaint, name='create_complaint'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
]