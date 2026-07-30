
from django.contrib import admin

from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ["reference_number", "patient", "bill_cost", "method", "status", "payment_date"]
    list_filter = ["method", "status", "payment_date"]
    search_fields = ["reference_number", "patient__first_name", "patient__last_name"]
    list_select_related = ["patient"]
