from django.http import HttpResponse
from django.shortcuts import render

from accounts.forms import LoginForm, RegistroForm

# TODO:
# código por e-mail para confirmar registro
# rota para esqueci a senha


def register_view(request):
    if request.method == "GET":
        return render(request, 'login.html', {
            'form': RegistroForm(),
            'action': '',
            'method': 'post'
        })

    form = RegistroForm(request.POST)
    if not form.is_valid():
        print(form.errors)
        return HttpResponse(b'deu erro')

    print(form.cleaned_data)

    return HttpResponse(b'oi')


def login_view(request):
    if request.method == "GET":
        return render(request, 'login.html', {
            'form': LoginForm(),
            'action': '',
            'method': 'post'
        })

    print(request.POST)
    return HttpResponse(b'oi')
