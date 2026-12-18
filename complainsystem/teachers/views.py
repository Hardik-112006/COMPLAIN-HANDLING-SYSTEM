from django.shortcuts import render

from django.http import HttpResponse

# we have imported this so that we can use csrf_exempt decorator 
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
from . forms import ComplaintForm


# added by Akshara to check the flow is workings
def hello(request):
    return HttpResponse("Hello from teachers app")

def create_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Complaint filed successfully!")
    else:
        form = ComplaintForm()

    return render(request, 'teachers/create_complaint.html', {'form': form})