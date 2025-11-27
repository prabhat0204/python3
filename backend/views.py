from django.contrib.auth import authenticate
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_protect
from django.utils.decorators import method_decorator
from django import forms
from django.contrib.auth.models import User

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

@method_decorator(csrf_protect, name='dispatch')
class LoginView(View):
    def post(self, request):
        form = LoginForm(request.POST)
        if not form.is_valid():
            return JsonResponse({'errors': form.errors}, status=400)

        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_active:
            return JsonResponse({'user': {'username': user.username, 'email': user.email}}, status=200)
        else:
            return JsonResponse({'error': 'Invalid credentials'}, status=401)