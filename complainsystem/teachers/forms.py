# necessary line 
from django import forms

from . models import Complaints, Teacher

from django.contrib.auth.hashers import make_password, check_password

# we have used (inherited) forms.ModelForm because it automatically saves the complaint to the database 
class ComplaintForm(forms.ModelForm):

    # It is a nested Python class used by Django to read configuration information.
    class Meta:

        # direct connection with the model so that automatically saves the fields
        # Use the Complaint model for this form.
        model = Complaints

        # these are the fields which will appear to be filled (mandatory) 
        fields = ['complaint_name', 'contact', 'title', 'description', 'category', 'location' ]

class SignupForm(forms.Form):

    username = forms.CharField(
        max_length=100
    )

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    email = forms.EmailField()

    def clean(self):

        # we have run clean() method of parent class forms.Form
        # returns dictionary
        cleaned_data = super().clean()

        password = cleaned_data.get("password")

        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password :

            raise forms.ValidationError(
                "Passwors do not match."
            )

        return cleaned_data

    def save(self) :

        username = self.cleaned_data["username"]

        password = self.cleaned_data["password"]

        email = self.cleaned_data["email"]

        hashed_password = make_password(password)

        return Teacher.objects.create(
            name=username,
            password=hashed_password,
            email=email,
        )

class LoginForm(forms.Form):

    username= forms.CharField(
        max_length=100
    )

    password = forms.CharField(
            widget=forms.PasswordInput
        )

    def cleaned(self):

        cleaned_data = super().clean()

        name = cleaned_data.get("username")
        password = cleaned_data.get("password")


        if name and password :

            try :

                user = Teacher.objects.get(
                    name=name
                )
                stored_password = user.password

            except( Teacher.DoesNotExist):

                raise forms.ValidationError("Invalid Password or Username")
        if not stored_password or not check_password(
                password,
                stored_password
            ):
            
                raise forms.ValidationError(
                    "Invalid username or password."
                )
        return cleaned_data



                

    