# config/urls.py
from django.contrib import admin
from django.urls import include, path
from alunos import views
from .form import LoginForm
from alunos.form import LoginForm 
# as_view transforma a view em função que o sistema
# URLS consegue invoca e rederiar o nosso template

from django.contrib.auth import views as auth_views 

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("alunos.urls")),
    path('contas/login/', auth_views.LoginView.as_view(Authentication_Form = LoginForm,
                                                      template_name="registration/login.html"), name='login'),
    path("contas/logout/",
    auth_views.LogoutView.as_view(),name="logout")                       ''                           
]
