from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import (
    EmployeeViewSet,
    AttendanceViewSet,
    employees_view,
    attendance_view
)

router = DefaultRouter()
router.register(r'api/employees', EmployeeViewSet)
router.register(r'api/attendance', AttendanceViewSet)

urlpatterns = router.urls + [
    path("employees/", employees_view, name="employees"),
    path("attendance/", attendance_view, name="attendance"),
]