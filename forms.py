from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError("Email is required.")
        return email

class ClientProfileForm(forms.Form):
    client_name = forms.CharField(max_length=100)
    financial_details = forms.DecimalField(max_digits=10, decimal_places=2)
    contact_details = forms.CharField(max_length=255)
    address = forms.CharField(max_length=255)
    email = forms.EmailField()

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and not forms.EmailField().clean(email):
            raise forms.ValidationError("Invalid email format.")
        return email