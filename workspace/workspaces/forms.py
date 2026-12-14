from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Account, Page, Workspace


class RegisterForm(UserCreationForm):
    email = forms.EmailField(max_length=150)

    class Meta:
        model = Account
        fields = ("email",)

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if Account.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = user.email
        if commit:
            user.save()
        return user


class WorkspaceForm(forms.ModelForm):
    class Meta:
        model = Workspace
        fields = ("name", "description")


class PageForm(forms.ModelForm):
    body = forms.CharField(required=False, max_length=100_000, widget=forms.Textarea(attrs={"rows": 12}))

    class Meta:
        model = Page
        fields = ("title", "body")




class LoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email", max_length=150)

    def clean(self):
        if self.cleaned_data.get("username"):
            self.cleaned_data["username"] = self.cleaned_data["username"].lower()
        return super().clean()


class MoveForm(forms.Form):
    parent = forms.ModelChoiceField(queryset=Page.objects.none(), required=False, label="New parent",
                                    empty_label="Workspace root")

    def __init__(self, pages, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["parent"].queryset = pages
