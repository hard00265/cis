from django.db import migrations, models


def migrate_roles(apps, schema_editor):
    Doctor = apps.get_model("users", "Doctor")
    Doctor.objects.filter(role="admin").update(role="administrator")
    Doctor.objects.filter(role="staff").update(role="doctor")


class Migration(migrations.Migration):

    dependencies = [("users", "0001_initial")]

    operations = [
        migrations.RunPython(migrate_roles, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="doctor",
            name="role",
            field=models.CharField(
                choices=[
                    ("administrator", "Administrator"),
                    ("doctor", "Doctor"),
                    ("receptionist", "Receptionist"),
                ],
                default="doctor",
                max_length=20,
            ),
        ),
    ]
