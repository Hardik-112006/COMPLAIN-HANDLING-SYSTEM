# necessary line 
from django import forms

from . models import Complaints

# we have used (inherited) forms.ModelForm because it automatically saves the complaint to the database 
class ComplaintForm(forms.ModelForm):

    # It is a nested Python class used by Django to read configuration information.
    class Meta:

        # direct connection with the model so that automatically saves the fields
        # Use the Complaint model for this form.
        model = Complaints

        # these are the fields which will appear to be filled (mandatory) 
        fields = ['complaint_name', 'contact', 'title', 'description', 'category', 'location' ]
