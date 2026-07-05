from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class SignUpForm(UserCreationForm):
    email = forms.EmailField()
    first_name = forms.CharField(max_length=120)
    last_name = forms.CharField(max_length=120, required=False)
    gender = forms.ChoiceField(choices=(("male", "Male"), ("female", "Female")))

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "gender", "password1", "password2")


class RememberMeAuthenticationForm(AuthenticationForm):
    remember_me = forms.BooleanField(required=False, initial=True)
