from django import forms #module chua toan bo xu ly Form cua Django
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField() #Trong User email co kieu la CharField, de o ben ngoai class Meta se ghi de thanh EmailField, tu dinh nghia
    class Meta:
        model = User
        fields = ['username', 'email']
        #List fields co cong dung liet ke cac thuoc tinh se co trong form

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image']