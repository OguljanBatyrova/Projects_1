from django import forms
from .models import Delivery
class DeliveryForm(forms.ModelForm):
    class Meta:
        model=Delivery
        fields=['date','time','number_of_guests','name','number']
        widgets={
            'date':forms.DateInput(attrs={'type':'date'}),
            'time':forms.TimeInput(attrs={'type':'time'}),
        }
