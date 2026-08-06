from django import forms

from accounts.models import Usuario


class RegistroForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nome', 'email']

    senha = forms.CharField(label="Senha")
    confirmacao_senha = forms.CharField(label="Confirme a senha")

    def clean(self):
        cleaned_data = super().clean()

        senha = cleaned_data.get('senha')
        confirmacao_senha = cleaned_data.get('confirmacao_senha')

        if senha != confirmacao_senha:
            raise forms.ValidationError('Senhas não são iguais.')

        return cleaned_data

    def clean_nome(self):
        cleaned_data = super().clean()
        nome: str | None = cleaned_data.get('nome')

        if not nome:
            raise forms.ValidationError('Nome é obrigatório.')

        if len(nome.split()) < 2:
            raise forms.ValidationError('O nome tem de ser completo.')

        return nome.lower().title()


class LoginForm(forms.Form):
    email = forms.EmailField()
    senha = forms.CharField()
