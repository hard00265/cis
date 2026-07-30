from django.contrib import admin

from .models import Record


@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = ["patient", "doctor", "diagnoses", "visit_date", "created_at"]
    list_filter = ["visit_date", "doctor", "diagnoses"]
    search_fields = ["patient__first_name", "patient__last_name", "doctor__name", "diagnoses"]
    list_select_related = ["patient", "doctor"]
