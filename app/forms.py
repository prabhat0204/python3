from django import forms

class ClientForm(forms.Form):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]

    client_name = forms.CharField(max_length=100, required=True)
    status = forms.ChoiceField(choices=STATUS_CHOICES, required=True)
    internal_flag = forms.BooleanField(required=False)
    crm_contact_id = forms.CharField(max_length=50, required=True)

    def clean_client_name(self):
        client_name = self.cleaned_data.get('client_name')
        if not client_name:
            raise forms.ValidationError("Client Name is required.")
        return client_name

    def clean_status(self):
        status = self.cleaned_data.get('status')
        if status not in dict(self.STATUS_CHOICES):
            raise forms.ValidationError("Invalid status selected.")
        return status

    def clean_crm_contact_id(self):
        crm_contact_id = self.cleaned_data.get('crm_contact_id')
        if not crm_contact_id:
            raise forms.ValidationError("CRM Contact ID is required.")
        return crm_contact_id