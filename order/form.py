from django import forms
from .models import Order

class OrederForm(forms.ModelForm):
    
    class Meta :
        model = Order
        fields = ['full_name','city','phone','address']
        wedget= {
                'full_name':forms.TextInput(attrs={
                    'class':'form-control',
                    'placeholder':'Enter the full name ....',
            }),
                'city':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter the city ....',
            }),                
                'phone':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter the number phone ....',
            }),
                'address':forms.Textarea(attrs={
                'class':'form-control',
                'placeholder':'Enter the address ....',
            }),
        }