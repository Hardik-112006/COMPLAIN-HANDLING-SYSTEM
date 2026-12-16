"""
URL configuration for complainsystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
<<<<<<< HEAD
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('teachers/', include('teachers.urls')), #added by akshara
=======
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('teachers/', include('teachers.urls')) # added by Akshara
>>>>>>> 9b85b4ea14e547d1e9ab0d599cd1b20e9a700cc2
]
