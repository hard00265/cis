
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from users.decorators import role_required
from users.permissions import ADMINISTRATOR, RECEPTIONIST

from .forms import PaymentForm
from .models import Payment


@role_required(ADMINISTRATOR, RECEPTIONIST)
def payment_list(request):
    query = request.GET.get("q", "").strip()
    method = request.GET.get("method", "")
    payment_date = request.GET.get("payment_date", "")
    status = request.GET.get("status", "")

    payments = Payment.objects.select_related("patient").order_by("-payment_date", "-pk")
    if query:
        payments = payments.filter(
            Q(patient__first_name__icontains=query)
            | Q(patient__last_name__icontains=query)
            | Q(reference_number__icontains=query)
        )
    if method:
        payments = payments.filter(method=method)
    if payment_date:
        payments = payments.filter(payment_date=payment_date)
    if status:
        payments = payments.filter(status=status)

    paginator = Paginator(payments, 10)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "payments/list.html", {
        "payments": page_obj.object_list,
        "page_obj": page_obj,
        "query": query,
        "selected_method": method,
        "selected_date": payment_date,
        "selected_status": status,
        "methods": Payment.Method.choices,
        "statuses": Payment.Status.choices,
    })


@role_required(ADMINISTRATOR, RECEPTIONIST)
def payment_detail(request, pk):
    payment = get_object_or_404(Payment.objects.select_related("patient"), pk=pk)
    return render(request, "payments/detail.html", {"payment": payment})


@role_required(ADMINISTRATOR, RECEPTIONIST)
def payment_create(request):
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save()
            messages.success(request, "Payment was recorded successfully.")
            return redirect("payments:detail", pk=payment.pk)
    else:
        form = PaymentForm()
    return render(request, "payments/form.html", {"form": form, "title": "Record payment"})


@role_required(ADMINISTRATOR, RECEPTIONIST)
def payment_update(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == "POST":
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            payment = form.save()
            messages.success(request, "Payment was updated.")
            return redirect("payments:detail", pk=payment.pk)
    else:
        form = PaymentForm(instance=payment)
    return render(request, "payments/form.html", {
        "form": form,
        "title": "Edit payment",
        "payment": payment,
    })


@role_required(ADMINISTRATOR, RECEPTIONIST)
def payment_delete(request, pk):
    payment = get_object_or_404(Payment.objects.select_related("patient"), pk=pk)
    if request.method == "POST":
        payment.delete()
        messages.success(request, "Payment was deleted.")
        return redirect("payments:list")
    return render(request, "payments/delete.html", {"payment": payment})
