from django import forms 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import *

class SignupForm(UserCreationForm):
    class Meta:
        model=BlogUserModel
        fields=["username","email","password1","password2",'role']

class LoginForm(AuthenticationForm):
    pass


class CategoryForm(forms.ModelForm):
    class Meta:
        model=CategoryModel
        fields="__all__"


class PostForm(forms.ModelForm):
    class Meta:
        model=PostModel
        fields="__all__"
        exclude=["author"]


class CommentForm(forms.ModelForm):
    class Meta:
        model=CommentModel
        fields="__all__"
        exclude=["author","post"]