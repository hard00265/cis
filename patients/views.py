from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from appointment.models import Appointment
from record.models import Record
from users.decorators import role_required
from users.permissions import ADMINISTRATOR, DOCTOR, RECEPTIONIST

from .forms import PatientForm
from .models import Patient


@role_required(ADMINISTRATOR, DOCTOR, RECEPTIONIST)
def patient_list(request):
    query = request.GET.get("q", "")
    patients = Patient.search(query)
    return render(request, "patients/list.html", {
        "patients": patients,
        "query": query,
    })


@role_required(ADMINISTRATOR, DOCTOR, RECEPTIONIST)
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    appointments = (
        Appointment.objects.filter(patient=patient)
        .select_related("doctor")
        .order_by("-date", "-time")[:10]
    )
    records = (
        Record.objects.filter(patient=patient)
        .select_related("doctor")
        .order_by("-visit_date", "-pk")
    )
    return render(request, "patients/detail.html", {
        "patient": patient,
        "appointments": appointments,
        "records": records,
    })


@role_required(ADMINISTRATOR, RECEPTIONIST)
def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(request, f"{patient.first_name} {patient.last_name} was registered successfully.")
            return redirect("patient_detail", pk=patient.pk)
    else:
        form = PatientForm()
    return render(request, "patients/form.html", {
        "form": form,
        "title": "Register patient",
    })


@role_required(ADMINISTRATOR, RECEPTIONIST)
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            patient = form.save()
            messages.success(request, f"{patient.first_name} {patient.last_name} was updated.")
            return redirect("patient_detail", pk=patient.pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, "patients/form.html", {
        "form": form,
        "title": "Edit patient",
        "patient": patient,
    })


@role_required(ADMINISTRATOR, RECEPTIONIST)
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        name = f"{patient.first_name} {patient.last_name}"
        patient.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect("patients")
    return render(request, "patients/delete.html", {"patient": patient})
