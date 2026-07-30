from django.db import models


class Patient(models.Model):
    first_name = models.CharField(max_length=55)
    last_name = models.CharField(max_length=55)

    GENDER_CHOICES = {
        "M": "Male",
        "F": "Female"
    }
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
    )
    dob = models.DateField()
    address = models.CharField(max_length=80)

    def register(self):
        pass

    def update(self):
        pass
    
    @classmethod
    def search(cls, query):
        if not query:
            return cls.objects.all()
            
        # Ensure 'return' is present here
        return cls.objects.filter(first_name__icontains=query)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"