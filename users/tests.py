from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from users.models import Doctor


class RBACPermissionsTest(TestCase):
    def setUp(self):
        # Create Administrator user
        self.admin_user = User.objects.create_superuser("adminuser", "admin@example.com", "password123")
        self.admin_profile = self.admin_user.doctor_profile
        self.admin_profile.role = Doctor.Role.ADMINISTRATOR
        self.admin_profile.save()

        # Create Doctor user
        self.doctor_user = User.objects.create_user("doctoruser", "doctor@example.com", "password123")
        self.doctor_profile = self.doctor_user.doctor_profile
        self.doctor_profile.role = Doctor.Role.DOCTOR
        self.doctor_profile.save()

        # Create Receptionist user
        self.receptionist_user = User.objects.create_user("receptionistuser", "receptionist@example.com", "password123")
        self.receptionist_profile = self.receptionist_user.doctor_profile
        self.receptionist_profile.role = Doctor.Role.RECEPTIONIST
        self.receptionist_profile.save()

    def test_unauthenticated_redirect(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, "/auth/login/")

    def test_admin_access(self):
        self.client.login(username="adminuser", password="password123")
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)
        self.assertEqual(self.client.get(reverse("patients")).status_code, 200)
        self.assertEqual(self.client.get(reverse("appointments:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("records:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("payments:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("reports:index")).status_code, 200)

    def test_doctor_access(self):
        self.client.login(username="doctoruser", password="password123")
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)
        self.assertEqual(self.client.get(reverse("patients")).status_code, 200)
        self.assertEqual(self.client.get(reverse("appointments:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("records:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("reports:index")).status_code, 200)
        # Doctor cannot access payments
        self.assertEqual(self.client.get(reverse("payments:list")).status_code, 403)

    def test_receptionist_access(self):
        self.client.login(username="receptionistuser", password="password123")
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)
        self.assertEqual(self.client.get(reverse("patients")).status_code, 200)
        self.assertEqual(self.client.get(reverse("appointments:list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("payments:list")).status_code, 200)
        # Receptionist cannot access records or reports or user management
        self.assertEqual(self.client.get(reverse("records:list")).status_code, 403)
        self.assertEqual(self.client.get(reverse("reports:index")).status_code, 403)
        self.assertEqual(self.client.get(reverse("user_list")).status_code, 403)

    def test_admin_user_management_crud(self):
        self.client.login(username="adminuser", password="password123")

        # 1. User List View
        response = self.client.get(reverse("user_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "doctoruser")
        self.assertContains(response, "receptionistuser")

        # 2. User Create View
        response = self.client.post(reverse("user_create"), {
            "username": "newuser",
            "email": "newuser@example.com",
            "first_name": "New",
            "last_name": "Staff",
            "role": Doctor.Role.DOCTOR,
            "password1": "ComplexPass123!",
            "password2": "ComplexPass123!",
        })
        self.assertRedirects(response, reverse("user_list"))
        new_user = User.objects.get(username="newuser")
        self.assertEqual(new_user.doctor_profile.role, Doctor.Role.DOCTOR)

        # 3. User Update View
        response = self.client.post(reverse("user_update", kwargs={"pk": new_user.pk}), {
            "username": "newuser",
            "email": "newuser_updated@example.com",
            "first_name": "New",
            "last_name": "StaffUpdated",
            "is_active": True,
            "role": Doctor.Role.RECEPTIONIST,
        })
        self.assertRedirects(response, reverse("user_list"))
        new_user.refresh_from_db()
        self.assertEqual(new_user.doctor_profile.role, Doctor.Role.RECEPTIONIST)

        # 4. User Delete View
        response = self.client.post(reverse("user_delete", kwargs={"pk": new_user.pk}))
        self.assertRedirects(response, reverse("user_list"))
        self.assertFalse(User.objects.filter(username="newuser").exists())

