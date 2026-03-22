from django.contrib import admin
from django.urls import path
from chat.views import user_login, user_logout, home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
]