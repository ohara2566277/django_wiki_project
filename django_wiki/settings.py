import os
from pathlib import Path

# --- Base ---
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'dummy-secret-key'
DEBUG = True
ALLOWED_HOSTS = []  # 開発中は空でOK。デプロイ時はホスト名を設定

# --- Apps ---
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # 自作アプリ
    'wiki',  
]

# --- Middleware ---
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# --- URLs / WSGI ---
ROOT_URLCONF = 'django_wiki.urls'
WSGI_APPLICATION = 'django_wiki.wsgi.application'

# --- Templates ---
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    # もしプロジェクト直下に templates/ を置くなら、ここに BASE_DIR / 'templates' を足す
    'DIRS': [],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.debug',
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
    ]},
}]

# --- Database ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR / 'db.sqlite3'),
    }
}

# --- Auth / Password ---
AUTH_PASSWORD_VALIDATORS = []
AUTH_USER_MODEL = 'wiki.User' 
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
# --- Internationalization ---
LANGUAGE_CODE = 'ja'
TIME_ZONE = 'Asia/Tokyo'
USE_I18N = True
USE_TZ = True

# --- Static files ---
STATIC_URL = '/static/'

# 存在するディレクトリのみ列挙してください。なければ作るか、この設定から外す
STATICFILES_DIRS = []
# 例：プロジェクト直下に static/ を作るなら
proj_static = BASE_DIR / 'static'
if proj_static.exists():
    STATICFILES_DIRS.append(proj_static)

# アプリ配下 wiki/static を使うなら、フォルダを作ってから有効化
wiki_static = BASE_DIR / 'wiki' / 'static'
if wiki_static.exists():
    STATICFILES_DIRS.append(wiki_static)

# 本番で collectstatic の出力先を使うなら（開発では必須ではない）
# STATIC_ROOT = BASE_DIR / 'staticfiles'

# --- Media files ---
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# --- Login redirects ---
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/logged_out/'

# outlook(email)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
DEFAULT_FROM_EMAIL = 'fki2566277@stu.o-hara.ac.jp'  # メールの送信元のアドレスを入力
EMAIL_HOST = 'smtp.office365.com'            # OutlookのSMPTサーバー　　　
EMAIL_PORT = 587                         # SMPTサーバーのポート番号
EMAIL_HOST_USER = 'fki2566277@stu.o-hara.ac.jp'     # Gmailのアドレスを入力
EMAIL_HOST_PASSWORD = 'Rizan4492' # Outlookのアプリ用パスワードを入力
EMAIL_USE_TLS = True # SMTP サーバと通信する際に TLS (セキュア) 接続を使う



# --- Default PK type (Django 3.2+ 推奨) ---
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  