# wiki/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
handled_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

class User(AbstractUser):
    email = models.EmailField('メールアドレス', unique=True, null=False, blank=False)

    REQUIRED_FIELDS = ['email']

class Page(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    password = models.CharField(max_length=50, blank=True, null=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='pages'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Contact(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField('お名前', max_length=100)
    email = models.EmailField('メールアドレス')
    subject = models.CharField('件名', max_length=200)
    message = models.TextField('本文')
    attachment = models.FileField('添付ファイル', upload_to='contacts/', blank=True, null=True)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    is_resolved = models.BooleanField('対応済み', default=False)
    handled_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        verbose_name='対応担当者',
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='handled_contacts'
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.subject} ({self.email})'