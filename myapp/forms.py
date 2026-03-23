from django import forms
from .models import Products,Task

def validate_username(value):
    if 'admin' in value.lower():
        raise forms.ValidationError("Username cannot be admin")
    

class RegistrationForm(forms.Form):
    username=forms.CharField(max_length=100,validators=[validate_username])
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput)

class ProfileForm(forms.Form):
    name=forms.CharField(max_length=100)
    profile_picture=forms.ImageField()
    
class ProductForm(forms.ModelForm):
    class Meta:
        model=Products
        fields=['name','price','description']

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'details', 'is_completed']
        #fields = ['title']

