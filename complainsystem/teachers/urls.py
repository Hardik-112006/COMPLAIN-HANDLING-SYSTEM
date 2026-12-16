<<<<<<< HEAD
from django.urls import path,include
=======
from django.urls import path
>>>>>>> 9b85b4ea14e547d1e9ab0d599cd1b20e9a700cc2

from . import views

urlpatterns = [
<<<<<<< HEAD
    path('hello/', views.hello, name='hello'), #added by akshara
=======

    path('hello', views.hello, name='hello'), # added by Akshara
>>>>>>> 9b85b4ea14e547d1e9ab0d599cd1b20e9a700cc2
]