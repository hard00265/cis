from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from users.models import Doctor
from users.decorators import role_required
from users.permissions import ADMINISTRATOR, DOCTOR

from .forms import RecordForm
from .models import Record


@role_required(ADMINISTRATOR, DOCTOR)
def record_list(request):
    query = request.GET.get("q", "").strip()
    doctor_id = request.GET.get("doctor", "")
    diagnosis = request.GET.get("diagnosis", "")
    visit_date = request.GET.get("visit_date", "")

    records = Record.objects.select_related("patient", "doctor").order_by("-visit_date", "-pk")
    if query:
        records = records.filter(
            Q(patient__first_name__icontains=query)
            | Q(patient__last_name__icontains=query)
            | Q(doctor__name__icontains=query)
            | Q(diagnoses__icontains=query)
        )
    if doctor_id.isdigit():
        records = records.filter(doctor_id=doctor_id)
    if diagnosis:
        records = records.filter(diagnoses=diagnosis)
    if visit_date:
        records = records.filter(visit_date=visit_date)

    paginator = Paginator(records, 10)
    page_obj = paginator.get_page(request.GET.get("page"))
    diagnoses = (
        Record.objects.exclude(diagnoses="")
        .order_by("diagnoses")
        .values_list("diagnoses", flat=True)
        .distinct()
    )
    return render(request, "records/list.html", {
        "records": page_obj.object_list,
        "page_obj": page_obj,
        "query": query,
        "selected_doctor": doctor_id,
        "selected_diagnosis": diagnosis,
        "selected_visit_date": visit_date,
        "doctors": Doctor.objects.filter(is_active=True).order_by("name"),
        "diagnoses": diagnoses,
    })


@role_required(ADMINISTRATOR, DOCTOR)
def record_detail(request, pk):
    record = get_object_or_404(Record.objects.select_related("patient", "doctor"), pk=pk)
    return render(request, "records/detail.html", {"record": record})


@role_required(ADMINISTRATOR, DOCTOR)
def record_create(request):
    if request.method == "POST":
        form = RecordForm(request.POST)
        if form.is_valid():
            record = form.save()
            messages.success(request, "Medical record was created successfully.")
            return redirect("records:detail", pk=record.pk)
    else:
        form = RecordForm()
    return render(request, "records/form.html", {"form": form, "title": "Create medical record"})


@role_required(ADMINISTRATOR, DOCTOR)
def record_update(request, pk):
    record = get_object_or_404(Record, pk=pk)
    if request.method == "POST":
        form = RecordForm(request.POST, instance=record)
        if form.is_valid():
            record = form.save()
            messages.success(request, "Medical record was updated.")
            return redirect("records:detail", pk=record.pk)
    else:
        form = RecordForm(instance=record)
    return render(request, "records/form.html", {
        "form": form,
        "title": "Edit medical record",
        "record": record,
    })


@role_required(ADMINISTRATOR, DOCTOR)
def record_delete(request, pk):
    record = get_object_or_404(Record.objects.select_related("patient", "doctor"), pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "Medical record was deleted.")
        return redirect("records:list")
    return render(request, "records/delete.html", {"record": record})
