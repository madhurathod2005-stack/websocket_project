from django.contrib import admin
from django.urls import path
from chat.views import user_login   # ✅ correct

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', user_login, name='login'),
]