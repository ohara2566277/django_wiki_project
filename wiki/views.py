from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth import login
from django.contrib import messages
from django.core.mail import EmailMessage
from django.conf import settings
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_http_methods

from .models import Page
from .forms import PageForm, SignUpForm, ContactForm


def home(request):
    query = request.GET.get('q', '').strip()
    if query:
        pages = Page.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).order_by('-created_at')
    else:
        pages = Page.objects.all().order_by('-created_at')
    return render(request, 'wiki/home.html', {'pages': pages, 'query': query})


def create(request):
    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            page = form.save(commit=False)
            page.author = request.user
            page.save()
            messages.success(request, 'ページを作成しました。')
            return redirect('home')
        else:
            messages.error(request, '入力内容を確認してください。')
    else:
        form = PageForm()
    return render(request, 'wiki/create.html', {'form': form})


def edit(request, pk):
    page = get_object_or_404(Page, pk=pk)
    # 自分のページのみ編集可能
    if page.author != request.user:
        messages.error(request, 'このページを編集する権限がありません。')
        return redirect('home')

    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            messages.success(request, 'ページを更新しました。')
            return redirect('home')
        else:
            messages.error(request, '入力内容を確認してください。')
    else:
        form = PageForm(instance=page)
    return render(request, 'wiki/edit.html', {'form': form, 'page': page})


def delete(request, pk):
    page = get_object_or_404(Page, pk=pk)
    # 自分のページのみ削除可能
    if page.author != request.user:
        messages.error(request, 'このページを削除する権限がありません。')
        return redirect('home')

    if request.method == 'POST':
        page.delete()
        messages.success(request, 'ページを削除しました。')
        return redirect('home')
    return render(request, 'wiki/delete.html', {'page': page})


def detail(request, pk):
    page = get_object_or_404(Page, pk=pk)

    # ページにパスワードが設定されている場合、照合が必要
    if page.password:
        if request.method == 'POST':
            input_pw = request.POST.get('password', '')
            if input_pw == page.password:
                return render(request, 'wiki/detail.html', {'page': page})
            else:
                # ロック画面のままエラーメッセージを表示
                return render(request, 'wiki/detail.html', {'locked': True, 'error': 'パスワードが違います'})
        # GET のときはロック画面を表示
        return render(request, 'wiki/detail.html', {'locked': True})

    # パスワード未設定ならそのまま表示
    return render(request, 'wiki/detail.html', {'page': page})


def signup(request):
    """
    新規ユーザー登録。
    - SignUpForm（メール必須、重複チェック、saveでuser.emailセット）を使用
    - 成功後はログインしてホームへ
    - バリデーション失敗時はメッセージ表示
    """
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'ユーザー登録が完了しました。ようこそ！')
            return redirect('home')
        else:
            messages.error(request, '入力内容を確認してください。')
    else:
        form = SignUpForm()
    return render(request, 'wiki/signup.html', {'form': form})


def contact(request):
    """
    お問い合わせ。
    - ContactForm でバリデーション（メール必須、添付サイズ上限）
    - EmailMessageで送信（複数添付ファイル対応）
    """
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            cd = form.cleaned_data
            subject = f"[お問い合わせ] {cd['subject']}"
            body = (
                f"お名前: {cd['name']}\n"
                f"メール: {cd['email']}\n"
                f"件名: {cd['subject']}\n\n"
                f"本文:\n{cd['message']}"
            )

            email = EmailMessage(
                subject=subject,
                body=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[cd['email']], 
            )

            # 添付ファイルをすべて追加
            if cd.get('attachment'):
                f = cd['attachment']
                email.attach(f.name, f.read(), f.content_type)

            try:
                email.send()
                messages.success(request, 'お問い合わせを送信しました。ありがとうございました。')
                return redirect('contact_thanks')
            except Exception as e:
                messages.error(request, f'メール送信に失敗しました: {e}')
        else:
            messages.error(request, '入力内容を確認してください。')
    else:
        form = ContactForm()

    return render(request, 'wiki/contact.html', {'form': form})


def contact_thanks(request):
    return render(request, 'wiki/contact_thanks.html')
