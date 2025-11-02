from django.db import models
from django.utils import timezone

# --- Department ---
class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# --- Employee ---
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='employees')
    date_joined = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} ({self.department.name})"


# --- Attendance ---
class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendance')
    date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=20, choices=[('Present', 'Present'), ('Absent', 'Absent'), ('Leave', 'Leave')])

    def __str__(self):
        return f"{self.employee.name} - {self.date} - {self.status}"


# --- Leave Types ---
class LeaveType(models.Model):
    name = models.CharField(max_length=50)
    max_days = models.IntegerField(default=10)

    def __str__(self):
        return self.name


# --- Leave Request ---
class LeaveRequest(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='leave_requests')
    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')], default='Pending')

    def __str__(self):
        return f"{self.employee.name} - {self.leave_type.name}"


# --- Payroll Input ---
class PayrollInput(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='payroll')
    basic_pay = models.DecimalField(max_digits=10, decimal_places=2)
    allowances = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    date = models.DateField(default=timezone.now)

    def net_salary(self):
        return self.basic_pay + self.allowances - self.deductions

    def __str__(self):
        return f"Payroll - {self.employee.name}"


# --- Requisition ---
class Requisition(models.Model):
    title = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=[('Open', 'Open'), ('Closed', 'Closed')], default='Open')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title


# --- Candidate ---
class Candidate(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    applied_for = models.ForeignKey(Requisition, on_delete=models.CASCADE)
    resume_link = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=[('Applied', 'Applied'), ('Interviewed', 'Interviewed'), ('Hired', 'Hired'), ('Rejected', 'Rejected')], default='Applied')

    def __str__(self):
        return f"{self.name} ({self.applied_for.title})"
