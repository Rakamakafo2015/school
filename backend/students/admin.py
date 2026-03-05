# backend/students/admin.py
from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone_number', 'is_active', 'enrollment_date')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('is_active', 'enrollment_date')
    date_hierarchy = 'enrollment_date'