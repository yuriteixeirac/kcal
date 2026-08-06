from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class UsuarioManager(BaseUserManager):
    def create_user(self, email: str, password: str, **extra):
        if not email:
            raise ValueError('e-mail é necessário.')

        email = self.normalize_email(email)

        usuario = Usuario(email=email, **extra)
        usuario.set_password(password)

        return usuario.save(using=self._db)

    def create_superuser(self, email: str, password: str, **extra):
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra)


class Usuario(AbstractUser):
    first_name = last_name = username = None

    nome = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    objects = UsuarioManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nome']
