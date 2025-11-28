from django import forms
from django.contrib.auth.models import User
from .models import Video,Post,Profile,Challenge,Transaction


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Repeat password', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password'] != cd['password2']:
            raise forms.ValidationError('Passwords do not match.')
        return cd['password2']

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    


class VideoForm(forms.ModelForm):
    
    class Meta:
        model = Video
        fields = ( 'video',)
        
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('content',)
        
class ProfilephotoForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('profile_pics',)
        
class ChallengeForm(forms.ModelForm):
    class Meta:
        model = Challenge
        fields = ['title', 'description', 'amount','duration']
        
class DepositForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ('amount',)

class WithdrawForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ('amount',)