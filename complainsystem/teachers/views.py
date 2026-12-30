from django.shortcuts import render, redirect

from django.http import HttpResponse

# we have imported this so that we can use csrf_exempt decorator 
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
from . forms import ComplaintForm, SignupForm, LoginForm

from . models import Complaints


# added by Akshara to check the flow is working
def hello(request):
    return HttpResponse("Hello from teachers app")

@csrf_exempt
def create_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            form.save()
            # id = Complaints.objects.get()
            return HttpResponse("Complaint filed successfully!")
        else :
            return HttpResponse("Complaint filed failed!")
    else:
        form = ComplaintForm()
        return render(request, 'teachers/create_complaint.html', {'form': form})

def signup(request):

    if request.method == "POST" :
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")

        return render(request, 'accounts/signup.html', {'form':form}, status = 200)

    else :
        form = SignupForm()
        return render(request, 'accounts/signup.html', {'form':form}, status = 403)

def login(request):

    if request.method == "POST" :
            form = LoginForm(request.POST)
            if form.is_valid():
                # no need to save the form in login as it is already saved
                # form.save()
                return redirect("dashboard")
    
            return render(request, 'accounts/login.html', {'form':form}, status = 200)
    
    else :
        form = LoginForm()
        return render(request, 'accounts/login.html', {'form':form}, status = 403)


