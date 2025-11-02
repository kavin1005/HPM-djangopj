# hrm/urls.py
from rest_framework import routers
from .views import *

router = routers.DefaultRouter()
router.register(r'departments', DepartmentViewSet)
router.register(r'employees', EmployeeViewSet)
router.register(r'attendance', AttendanceViewSet)
router.register(r'leave-types', LeaveTypeViewSet)
router.register(r'leave-requests', LeaveRequestViewSet)
router.register(r'payroll-inputs', PayrollInputViewSet)
router.register(r'requisitions', RequisitionViewSet)
router.register(r'candidates', CandidateViewSet)

urlpatterns = router.urls
