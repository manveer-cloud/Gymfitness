from django import forms
from .models import Member, Trainer, Session,Payment,YourUserModel

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'phone', 'membership_type', 'membership_start', 'membership_end']
        widgets = {
            'membership_start': forms.DateInput(attrs={'type': 'date'}),
            'membership_end': forms.DateInput(attrs={'type': 'date'}),
        }

class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name', 'specialty', 'phone']

class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['title', 'trainer', 'start', 'end', 'room', 'spots_available']
        widgets = {
            'start': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class Registration(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']


class PaymentForm(forms.ModelForm):

    class Meta:
        model=Payment
        fields=['user','amount','date','description']
       
# class SignUpForm(forms.ModelForm):
#     class Meta:
#         model=YourUserModel
#         fields=['username','email','password']
# class Tweetform(forms.ModelForm):
#     class Meta:
#         model=Tweet
#         fields='__all__'


# class UserRegistrationForm(UserCreationForm):
#     email=forms.EmailField()
#     class Meta:
#         model=User
#         fields=('username','email','password1','password2')

# # class MemberForm(forms.ModelForm):
# #     class Meta:
# #         model = Member
# #         fields = '__all__'

# # class EquipmentForm(forms.ModelForm):
# #     class Meta:
# #         model = Equipment
# #         fields = '__all__'

# # class PlanForm(forms.ModelForm):
# #     class Meta:
# #         model = Plan
# #         fields = '__all__'