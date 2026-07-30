
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from users.models import Doctor
from users.decorators import role_required
from users.permissions import ADMINISTRATOR, DOCTOR, RECEPTIONIST, get_user_role

from .forms import AppointmentForm, AppointmentStatusForm
from .models import Appointment


@role_required(ADMINISTRATOR, DOCTOR, RECEPTIONIST)
def appointment_list(request):
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")
    doctor_id = request.GET.get("doctor", "")

    appointments = Appointment.objects.select_related("patient", "doctor").order_by("-date", "time")
    if query:
        appointments = appointments.filter(
            Q(patient__first_name__icontains=query)
            | Q(patient__last_name__icontains=query)
        )
    if status:
        appointments = appointments.filter(status=status)
    if doctor_id.isdigit():
        appointments = appointments.filter(doctor_id=doctor_id)

    paginator = Paginator(appointments, 10)
    page_obj = paginator.get_page(request.GET.get("page"))
    statuses = (
        Appointment.objects.exclude(status="")
        .order_by("status")
        .values_list("status", flat=True)
        .distinct()
    )

    return render(request, "appointments/list.html", {
        "page_obj": page_obj,
        "appointments": page_obj.object_list,
        "query": query,
        "selected_status": status,
        "selected_doctor": doctor_id,
        "statuses": statuses,
        "doctors": Doctor.objects.filter(is_active=True).order_by("name"),
    })


@role_required(ADMINISTRATOR, DOCTOR, RECEPTIONIST)
def appointment_detail(request, pk):
    appointment = get_object_or_404(
        Appointment.objects.select_related("patient", "doctor"), pk=pk
    )
    return render(request, "appointments/detail.html", {"appointment": appointment})


@role_required(ADMINISTRATOR, RECEPTIONIST)
def appointment_create(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save()
            messages.success(request, "Appointment was scheduled successfully.")
            return redirect("appointments:detail", pk=appointment.pk)
    else:
        form = AppointmentForm()
    return render(request, "appointments/form.html", {
        "form": form,
        "title": "Schedule appointment",
    })


@role_required(ADMINISTRATOR, DOCTOR, RECEPTIONIST)
def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    is_doctor = get_user_role(request.user) == DOCTOR
    form_class = AppointmentStatusForm if is_doctor else AppointmentForm
    if request.method == "POST":
        form = form_class(request.POST, instance=appointment)
        if form.is_valid():
            appointment = form.save()
            messages.success(request, "Appointment was updated.")
            return redirect("appointments:detail", pk=appointment.pk)
    else:
        form = form_class(instance=appointment)
    return render(request, "appointments/form.html", {
        "form": form,
        "title": "Update appointment status" if is_doctor else "Edit appointment",
        "appointment": appointment,
    })


@role_required(ADMINISTRATOR, RECEPTIONIST)
def appointment_delete(request, pk):
    appointment = get_object_or_404(
        Appointment.objects.select_related("patient", "doctor"), pk=pk
    )
    if request.method == "POST":
        appointment.delete()
        messages.success(request, "Appointment was deleted.")
        return redirect("appointments:list")
    return render(request, "appointments/delete.html", {"appointment": appointment})
