# necessary line 
from django import forms

from . models import Complaints


class ComplaintForm(forms.ModelForm):

    class Meta:

        model = Complaints

        fields = ['complaint_name', 'contact', 'title', 'description', 'category', 'location' ]
