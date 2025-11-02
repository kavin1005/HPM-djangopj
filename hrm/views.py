from rest_framework import viewsets
from .models import Department, Employee, Attendance, LeaveType, LeaveRequest, PayrollInput, Requisition, Candidate
from .serializers import DepartmentSerializer, EmployeeSerializer, AttendanceSerializer, LeaveTypeSerializer, LeaveRequestSerializer, PayrollInputSerializer, RequisitionSerializer, CandidateSerializer

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer


class LeaveTypeViewSet(viewsets.ModelViewSet):
    queryset = LeaveType.objects.all()
    serializer_class = LeaveTypeSerializer


class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.all()
    serializer_class = LeaveRequestSerializer


class PayrollInputViewSet(viewsets.ModelViewSet):
    queryset = PayrollInput.objects.all()
    serializer_class = PayrollInputSerializer


class RequisitionViewSet(viewsets.ModelViewSet):
    queryset = Requisition.objects.all()
    serializer_class = RequisitionSerializer


class CandidateViewSet(viewsets.ModelViewSet):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer
