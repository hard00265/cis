from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from appointment.models import Appointment

from .forms import PatientForm
from .models import Patient


@login_required
def patient_list(request):
    query = request.GET.get("q", "")
    patients = Patient.search(query)
    return render(request, "patients/list.html", {
        "patients": patients,
        "query": query,
    })


@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    appointments = (
        Appointment.objects.filter(patient=patient)
        .select_related("doctor")
        .order_by("-date", "-time")[:10]
    )
    return render(request, "patients/detail.html", {
        "patient": patient,
        "appointments": appointments,
    })


@login_required
def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save(commit=False)
            patient.register()
            messages.success(request, f"{patient.full_name} was registered successfully.")
            return redirect("patients:detail", pk=patient.pk)
    else:
        form = PatientForm()
    return render(request, "patients/form.html", {
        "form": form,
        "title": "Register patient",
    })


@login_required
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            patient.update(**form.cleaned_data)
            messages.success(request, f"{patient.full_name} was updated.")
            return redirect("patients:detail", pk=patient.pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, "patients/form.html", {
        "form": form,
        "title": "Edit patient",
        "patient": patient,
    })