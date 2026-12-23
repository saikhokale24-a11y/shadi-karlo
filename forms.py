from django import forms
from django.contrib.auth.models import User
from .models import Profile


class RegisterForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    gender = forms.ChoiceField(
        choices=Profile.GENDER_CHOICES
    )

    age = forms.IntegerField(min_value=18, max_value=100)

    city = forms.CharField(max_length=100)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        exclude = ['user', 'is_verified', 'created_at']

        widgets = {
            'about': forms.Textarea(attrs={'rows': 4}),
        }
