from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

from .models import Page

User = get_user_model()


class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = ['title', 'content', 'image', 'password']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 8}),
        }


class SignUpForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label='メールアドレス',
        help_text='有効なメールアドレスを入力してください。'
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if not email:
            raise forms.ValidationError('メールアドレスは必須です。')
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('このメールアドレスは既に使用されています。')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class ContactForm(forms.Form):
    name = forms.CharField(label='お名前')
    email = forms.EmailField(
        required=True,
        label='メールアドレス',
        help_text='有効なメールアドレスを入力してください。'
    )
    subject = forms.CharField(label='件名')
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 6}), label='本文')
    attachment = forms.FileField(
        required=False,
        label='添付ファイル（任意）'
    )

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if not email:
            raise forms.ValidationError('メールアドレスは必須です。')
        return email

    def clean_attachments(self):
        files = self.cleaned_data.get('attachments')
        if f and f.size>5*1024*1024:
            raise forms.ValidationError(f"{f.name} は 5MB を超えています。")
        return files