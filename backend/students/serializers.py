# backend/students/serializers.py
from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__' # Включаем все поля модели Student
        # Или можно перечислить поля явно:
        # fields = ['id', 'first_name', 'last_name', 'date_of_birth', 'email', 'phone_number', 'enrollment_date', 'is_active']