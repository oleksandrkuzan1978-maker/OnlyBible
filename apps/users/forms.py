from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.utils.translation import gettext_lazy as _

from .models import User

class OnlyBibleUserCreationForm(UserCreationForm):
    """Form for creating a new OnlyBible user."""

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('email', 'username')
        labels = {
            "username": _("Your name"),
        }
        help_texts = {
            "username": _("How should OnlyBible address you?"),
        }

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()

    def clean_username(self):
        return self.cleaned_data['username'].strip()


class OnlyBibleUserChangeForm(UserChangeForm):
    """Form for updating an existing OnlyBible user."""
    class Meta(UserChangeForm.Meta):
        model = User
        fields = "__all__"

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()


class ProfileForm(forms.ModelForm):
    """Form for editing the user's personal profile."""
    class Meta:
        model = User
        fields = ('username',)
        labels = {'username': _("Your name")}