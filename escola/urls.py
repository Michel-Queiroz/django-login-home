
from django.contrib import admin
from django.urls import path
from contas import views as v

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',v.home ,name='home'),
    path('login/',v.login_view ,name='login'),
    path('logout/',v.logout_view ,name='logout'),
    path('registrar/',v.registrar_view ,name='registrar'),
    path('perfil/',v.perfil ,name='perfil'),
]
