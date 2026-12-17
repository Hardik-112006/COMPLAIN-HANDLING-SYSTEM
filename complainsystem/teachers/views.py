from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.
from . forms import ComplaintForm





# added by Akshara to check the flow is workings
def hello(request):
    return HttpResponse("Hello from teachers app")

def create_complaint(request):

    if request.method == "POST" :

        form = ComplaintForm(request.POST)

        if form.is_valid() :
            form.save()
            return HttpResponse("Complaint filed successfully!")

        else :
        
            return HttpResponse("Invalid fields")

    else :
        form = ComplaintForm()
        return HttpResponse("Get request received")