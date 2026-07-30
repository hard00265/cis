from django.db.models import Sum
from django.shortcuts import render
from django.utils import timezone

from appointment.models import Appointment
from payment.models import Payment
from patients.models import Patient
from record.models import Record
from users.models import Doctor
from users.decorators import role_required
from users.permissions import ADMINISTRATOR, DOCTOR, RECEPTIONIST, get_user_role


@role_required(ADMINISTRATOR, DOCTOR, RECEPTIONIST)
def index(request):
    today = timezone.localdate()
    role = get_user_role(request.user)

    stats = {
        "patients": Patient.objects.count(),
        "appointments": Appointment.objects.count(),
        "appointments_today": Appointment.objects.filter(date=today).count(),
        "pending_appointments": Appointment.objects.filter(status__iexact="pending").count(),
        "completed_appointments": Appointment.objects.filter(status__iexact="completed").count(),
        "active_doctors": Doctor.objects.filter(is_active=True).count(),
    }

    if role in (ADMINISTRATOR, RECEPTIONIST):
        stats.update({
            "payments": Payment.objects.count(),
            "payments_today": Payment.objects.filter(payment_date=today).count(),
            "revenue": Payment.objects.filter(status=Payment.Status.COMPLETED).aggregate(
                total=Sum("bill_cost")
            )["total"] or 0,
            "revenue_today": Payment.objects.filter(
                payment_date=today, status=Payment.Status.COMPLETED
            ).aggregate(total=Sum("bill_cost"))["total"] or 0,
        })

    if role in (ADMINISTRATOR, DOCTOR):
        stats.update({
            "records": Record.objects.count(),
            "records_today": Record.objects.filter(created_at__date=today).count(),
        })

    context = {
        "doctor": getattr(request.user, "doctor_profile", None),
        "stats": stats,
        "todays_appointments": (
            Appointment.objects.filter(date=today)
            .select_related("patient", "doctor")
            .order_by("time")[:5]
        ),
    }

    if role in (ADMINISTRATOR, RECEPTIONIST):
        context["recent_payments"] = Payment.objects.select_related("patient").order_by("-payment_date", "-pk")[:5]

    if role in (ADMINISTRATOR, DOCTOR):
        context["recent_records"] = Record.objects.select_related("patient", "doctor").order_by("-created_at")[:5]

    return render(request, "dashboard/index.html", context)
