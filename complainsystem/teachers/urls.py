from django.urls import path,include

from . import views

urlpatterns = [
    path('hello/', views.hello, name='hello'), #added by akshara
]