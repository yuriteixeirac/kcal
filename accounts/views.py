from django.http import HttpResponse
from django.shortcuts import render

from accounts.forms import LoginForm, RegistroForm

# TODO:
# código por e-mail para confirmar registro
# rota para esqueci a senha


def register_view(request):
    if request.method == "GET":
        return render(request, 'login.html', {
            'form': RegistroForm()
        })

    print(request.POST)
    return HttpResponse(b'oi')


def login_view(request):
    if request.method == "GET":
        return render(request, 'login.html', {
            'form': LoginForm()
        })

    print(request.POST)
    return HttpResponse(b'oi')
