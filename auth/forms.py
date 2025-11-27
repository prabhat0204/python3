from django import forms

class ActivationForm(forms.Form):
    password = forms.CharField(
        max_length=128,
        widget=forms.PasswordInput,
        required=True,
        help_text='Enter a secure password.'
    )
    password_conf = forms.CharField(
        max_length=128,
        widget=forms.PasswordInput,
        required=True,
        help_text='Confirm your password.'
    )

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_conf = cleaned_data.get("password_conf")

        if password and password_conf and password != password_conf:
            raise forms.ValidationError("Passwords do not match.")

        if len(password) < 8:
            raise forms.ValidationError("Password must be at least 8 characters long.")

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        required=True,
        help_text='Enter your registered email address.'
    )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        # Add validation logic to check if the email exists in the database
        return email

    def handle_submission(self):
        # Logic to handle form submission and send password reset email
        pass