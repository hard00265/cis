from django.shortcuts import render
from appointment.models import Appointment
from payment.models import Payment
from record.models import Record
from users.decorators import role_required
from users.permissions import ADMINISTRATOR, DOCTOR, get_user_role


@role_required(ADMINISTRATOR, DOCTOR)
def report_index(request):
    role = get_user_role(request.user)
    context = {
        "records_count": Record.objects.count(),
        "appointments_count": Appointment.objects.count(),
    }
    if role == ADMINISTRATOR:
        context["payments_count"] = Payment.objects.count()
    return render(request, "reports/index.html", context)
