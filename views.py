from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views import View
from .models import Client
from .forms import ClientForm

def unauthorized_view(request):
    requested_uri = request.path
    default_comment = f"I tried visiting '{requested_uri}' on your website, but apparently I'm not authorised to access that. Can you help me?"
    context = {
        'requested_uri': requested_uri,
        'default_comment': default_comment,
    }
    return render(request, '401_view.html', context)

def forbidden_view(request):
    response_content = """
    <html>
        <head><title>403 Forbidden</title></head>
        <body>
            <h1>403 Forbidden</h1>
            <p>Directory access is forbidden.</p>
        </body>
    </html>
    """
    return HttpResponse(response_content, content_type='text/html', status=403)

class ClientProfileView(View):
    def get(self, request, client_id=None):
        if client_id:
            client = Client.objects.get(id=client_id)
            form = ClientForm(instance=client)
        else:
            form = ClientForm()
        
        regions = self.get_regions()  # Fetch regions
        currencies = self.get_currencies()  # Fetch currencies
        payment_terms = self.get_payment_terms()  # Fetch payment terms
        
        context = {
            'form': form,
            'regions': regions,
            'currencies': currencies,
            'payment_terms': payment_terms,
        }
        return render(request, 'client_profile_view.html', context)

    def post(self, request, client_id=None):
        if client_id:
            client = Client.objects.get(id=client_id)
            form = ClientForm(request.POST, instance=client)
        else:
            form = ClientForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect('success_url')  # Redirect to a success page
        else:
            context = {
                'form': form,
                'error_messages': form.errors,
            }
            return render(request, 'client_profile_view.html', context)

    def get_regions(self):
        # Implement logic to fetch regions
        return []

    def get_currencies(self):
        # Implement logic to fetch currencies
        return []

    def get_payment_terms(self):
        # Implement logic to fetch payment terms
        return []