from django import forms

class NewClientUserForm(forms.Form):
    client_id = forms.CharField(
        max_length=100,
        error_messages={
            'required': 'Client ID is required.',
            'max_length': 'Client ID cannot exceed 100 characters.'
        }
    )
    name = forms.CharField(
        max_length=200,
        error_messages={
            'required': 'Full name is required.',
            'max_length': 'Full name cannot exceed 200 characters.'
        }
    )
    email = forms.EmailField(
        error_messages={
            'required': 'Email is required.',
            'invalid': 'Enter a valid email address.'
        }
    )
    password = forms.CharField(
        widget=forms.PasswordInput,
        error_messages={
            'required': 'Password is required.'
        }
    )
    require_activation = forms.BooleanField(required=False) 

    def clean(self):
        cleaned_data = super().clean()
        client_id = cleaned_data.get("client_id")
        name = cleaned_data.get("name")
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if not client_id or not name or not email or not password:
            raise forms.ValidationError("All fields are required.")