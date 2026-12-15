from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.

# added by Akshara to check the flow is workings
def hello(request):
    return HttpResponse("Hello from teachers app")