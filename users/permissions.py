from .models import Doctor


ADMINISTRATOR = Doctor.Role.ADMINISTRATOR
DOCTOR = Doctor.Role.DOCTOR
RECEPTIONIST = Doctor.Role.RECEPTIONIST


def get_user_role(user):
    if not user.is_authenticated:
        return None
    if user.is_superuser:
        return ADMINISTRATOR
    profile = getattr(user, "doctor_profile", None)
    return profile.role if profile else None


def has_role(user, *roles):
    return get_user_role(user) in roles


def permissions(request):
    role = get_user_role(request.user)
    is_administrator = role == ADMINISTRATOR
    is_doctor = role == DOCTOR
    is_receptionist = role == RECEPTIONIST

    return {
        "role": role,
        "is_administrator": is_administrator,
        "is_doctor": is_doctor,
        "is_receptionist": is_receptionist,
        "view_dashboard": role is not None,
        "view_patients": role in (ADMINISTRATOR, DOCTOR, RECEPTIONIST),
        "manage_patients": role in (ADMINISTRATOR, RECEPTIONIST),
        "view_appointments": role in (ADMINISTRATOR, DOCTOR, RECEPTIONIST),
        "manage_appointments": role in (ADMINISTRATOR, RECEPTIONIST),
        "update_appointment_status": role in (ADMINISTRATOR, DOCTOR, RECEPTIONIST),
        "view_payments": role in (ADMINISTRATOR, RECEPTIONIST),
        "manage_payments": role in (ADMINISTRATOR, RECEPTIONIST),
        "view_medical_records": role in (ADMINISTRATOR, DOCTOR),
        "manage_medical_records": role in (ADMINISTRATOR, DOCTOR),
        "view_reports": role in (ADMINISTRATOR, DOCTOR),
        "manage_users": is_administrator,
        "access_settings": is_administrator,
    }

