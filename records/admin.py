
from django.contrib import admin
from .models import Patient
# Register your models here.

class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'age', 'gender',
        'disease', 'doctor',
        'checked_date', 'follow_up_date'
    )
    search_fields = ('name', 'disease', 'doctor')
    list_filter = ('gender', 'doctor')
    
admin.site.register(Patient, PatientAdmin)
