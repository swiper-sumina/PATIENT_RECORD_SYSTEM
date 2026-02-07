from django.db import models

class Patient(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    disease = models.CharField(max_length=200)
    doctor = models.CharField(max_length=100)

    checked_date = models.DateField()
    follow_up_date = models.DateField(null=True, blank=True)

    remarks = models.TextField(blank=True)

    def __str__(self):
        return self.name
