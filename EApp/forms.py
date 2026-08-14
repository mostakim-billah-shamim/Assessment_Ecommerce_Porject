from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from .models import *


class BaseForm(forms.ModelForm):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})
    


class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['user', 'username', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})



class LoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})



class PassChangeForm(PasswordChangeForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})



class AdminForm(BaseForm):
    class Meta:
        model = AdminModel
        exclude = ['user']



class CustomerForm(BaseForm):
    class Meta:
        model = CustomerModel
        exclude = ['user']



class CategoryForm(BaseForm):
    class Meta:
        model = CategoryModel
        fields = '__all__'



class ProductForm(BaseForm):
    class Meta:
        model = ProductModel
        exclude = ['user']

