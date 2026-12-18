# necessary line 
from django import forms

from . models import Complaints

# inherits forms.ModelForm not forms.Form 
# the reason is forms>ModelForm has save() method which is use to save form in database
class ComplaintForm(forms.ModelForm):

    class Meta:

        model = Complaints

        fields = ['complaint_name', 'contact', 'title', 'description', 'category', 'location' ]
