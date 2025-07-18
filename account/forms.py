from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Account
from django.contrib.auth import authenticate

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Parolă')
    confirm_password = forms.CharField(widget=forms.PasswordInput, label='Confirmă parola')

    class Meta:
        model = Account
        fields = ['email', 'username', 'nume_prenume', 'statut', 'institutie', 'password']
        labels = {
            'email': 'Adresă de email',
            'username': 'Nume de utilizator',
            'nume_prenume': 'Nume și prenume',
            'statut': 'Statut',
            'institutie': 'Instituție',
        }


        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['statut'].widget.attrs.update({'id': 'id_statut'})
            self.fields['institutie'].widget.attrs.update({'id': 'institutie-div'})

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm = cleaned_data.get("confirm_password")

        if password != confirm:
            raise forms.ValidationError("Parolele nu coincid.")

        return cleaned_data

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput, label='Parolă')

    def clean(self):
        email = self.cleaned_data.get('email')
        password = self.cleaned_data.get('password')
        user = authenticate(email=email, password=password)

        if not user:
            raise forms.ValidationError("Email sau parolă invalidă.")
        
        if not user.is_approved:
            raise forms.ValidationError("Contul tău nu a fost aprobat încă de administrator.")
        self.cleaned_data['user'] = user
        return self.cleaned_data
    
