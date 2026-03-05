# backend/students/urls.py
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet) # Регистрируем ViewSet для маршрута '/students'

urlpatterns = router.urls