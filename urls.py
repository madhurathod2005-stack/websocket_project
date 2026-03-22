from django.contrib import admin
from django.urls import path, include
from chat import views
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.user_login, name='login'),  # your login view
    path('logout/', views.user_logout, name='logout'),  # optional
    path('', views.chat_room, name='chat_room'),
    path('chat/<str:room_name>/', views.room, name='room'),  # chat room view
    path('accounts/', include('django.contrib.auth.urls')),  # Django auth
    path('chat/', include('chat.urls')),  # this line requires chat/urls.py to exist
]