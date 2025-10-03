
# Register your models here.
from django.contrib import admin
from .models import StudentProfile, Internship, MonthlyReport

# Register your models here to make them visible in the admin panel.
admin.site.register(StudentProfile)
admin.site.register(Internship)
admin.site.register(MonthlyReport)