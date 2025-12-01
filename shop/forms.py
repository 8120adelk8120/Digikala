from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm , UserChangeForm , SetPasswordForm
from django import forms

class UpdatePasswordForm(SetPasswordForm):
        new_password1 =  forms.CharField(
        label = "",
        max_length=50,
        widget= forms.PasswordInput(attrs={
            'class':'form-control',
            'name':'password',
            'type':'password',
            'placeholder':'رمز بالای ۸ کاراکتر را وارد کنید'
            }
        )
    )
        new_password2 = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.PasswordInput(attrs={
            'class':'form-control',
            'name':'password',
            'type':'password',
            'placeholder':'دوباره رمز خود را وارد کنید'
            }
        )
    )
        class Meta:
            model = User
            fields = ['new_password1','new_password2'] 
  




class UpdateUserForm(UserChangeForm):
    password = None
    first_name = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'نام خود را وارد کنید'})
    )
    last_name = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'نام خانوادگی را وارد کنید'})
    )
    email = forms.EmailField(
        label = "",
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'ایمیل خود را وارد کنید'})
    )
    username = forms.CharField(
        label = "",
        max_length=20,
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'نام کاربری'})
    
    )
    class Meta:
        model = User
        fields = ('first_name','last_name','email','username')






class SignupForm(UserCreationForm):
    first_name = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'نام خود را وارد کنید'})
    )
    last_name = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'نام خانوادگی را وارد کنید'})
    )
    email = forms.EmailField(
        label = "",
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'ایمیل خود را وارد کنید'})
    )
    username = forms.CharField(
        label = "",
        max_length=20,
        widget= forms.TextInput(attrs={'class': 'form-control' , 'placeholder':'نام کاربری'})
    )
    password1 = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.PasswordInput(attrs={
            'class':'form-control',
            'name':'password',
            'type':'password',
            'placeholder':'رمز بالای ۸ کاراکتر را وارد کنید'
            }
        )
    )
    password2 = forms.CharField(
        label = "",
        max_length=50,
        widget= forms.PasswordInput(attrs={
            'class':'form-control',
            'name':'password',
            'type':'password',
            'placeholder':'دوباره رمز خود را وارد کنید'
            }
        )
    )
    class Meta:
        model = User
        fields = ('first_name','last_name','email','username','password1','password2')

