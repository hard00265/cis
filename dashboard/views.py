from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from appointment.models import Appointment
from patients.models import Patient
from users.models import Doctor


@login_required
def index(request):
    today = timezone.localdate()
    context = {
        "doctor": request.user.doctor_profile,
        "stats": {
            "patients": Patient.objects.count(),
            "appointments_today": Appointment.objects.filter(date=today).count(),
            "active_doctors": Doctor.objects.filter(is_active=True).count(),
        },
        "todays_appointments": (
            Appointment.objects.filter(date=today)
            .select_related("patient", "doctor")
            .order_by("time")[:5]
        ),
    }
    return render(request, "dashboard/index.html", context)