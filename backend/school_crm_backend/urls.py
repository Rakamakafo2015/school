# backend/school_crm_backend/urls.py
from django.contrib import admin
from django.urls import path, include # <--- ДОБАВЬТЕ include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('students.urls')), # <--- ДОБАВЬТЕ ЭТУ СТРОКУ
    # Здесь будут другие пути для API, например, path('api/users/', include('users.urls')) и т.д.
]