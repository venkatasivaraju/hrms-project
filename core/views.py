from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import Employee, Attendance
from .serializers import EmployeeSerializer, AttendanceSerializer
from django.shortcuts import render, redirect
from django.contrib import messages



class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

def employees_view(request):
    if request.method == "POST":
        employee_id = request.POST.get("employee_id")
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        department = request.POST.get("department")

        if not employee_id or not full_name or not email or not department:
            messages.error(request, "All fields are required.")
        else:
            if Employee.objects.filter(employee_id=employee_id).exists():
                messages.error(request, "Employee ID already exists.")
            elif Employee.objects.filter(email=email).exists():
                messages.error(request, "Email already exists.")
            else:
                Employee.objects.create(
                    employee_id=employee_id,
                    full_name=full_name,
                    email=email,
                    department=department
                )
                messages.success(request, "Employee added successfully.")
                return redirect("employees")

    employees = Employee.objects.all()
    return render(request, "core/employees.html", {"employees": employees})

def delete_employee(request, id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    messages.success(request, "Employee deleted successfully.")
    return redirect("employees")

def attendance_view(request):
    if request.method == "POST":
        employee_id = request.POST.get("employee_id")
        date = request.POST.get("date")
        status = request.POST.get("status")

        if not employee_id or not date or not status:
            messages.error(request, "All fields are required.")
        else:
            employee = Employee.objects.get(id=employee_id)

            if Attendance.objects.filter(employee=employee, date=date).exists():
                messages.error(request, "Attendance already marked for this date.")
            else:
                Attendance.objects.create(
                    employee=employee,
                    date=date,
                    status=status
                )
                messages.success(request, "Attendance marked successfully.")
                return redirect("attendance")

    employees = Employee.objects.all()
    attendance_records = Attendance.objects.all().order_by("-date")

    return render(request, "core/attendance.html", {
        "employees": employees,
        "attendance_records": attendance_records
    })