from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

# Model to store student-specific information, linked to the default User model
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nim = models.CharField(max_length=10, unique=True)
    program_studi = models.CharField(max_length=100)
    angkatan = models.IntegerField()
    jenis_kelamin = models.CharField(max_length=20)
    kontak_wa = models.CharField(max_length=20)
    bukti_konsultasi = models.FileField(upload_to='documents/')
    bukti_sptjm = models.FileField(upload_to='documents/')
    cv = models.FileField(upload_to='cvs/', null=True, blank=True)
    
    def __str__(self):
        return self.user.username

# Model for internship confirmation details
class Internship(models.Model):
    student = models.OneToOneField(StudentProfile, on_delete=models.CASCADE)
    periode_magang = models.CharField(max_length=100)
    posisi = models.CharField(max_length=100)
    nama_perusahaan = models.CharField(max_length=200)
    alamat_perusahaan = models.TextField()
    bidang_usaha = models.CharField(max_length=150)
    nama_supervisor = models.CharField(max_length=150)
    email_supervisor = models.EmailField()
    kontak_wa_supervisor = models.CharField(max_length=20, blank=True)
    surat_penerimaan = models.FileField(upload_to='acceptance_letters/')

    def __str__(self):
        return f"{self.student.user.username} - {self.nama_perusahaan}"

# Model for monthly progress reports
class MonthlyReport(models.Model):
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    report_date = models.DateField(auto_now_add=True)
    profil_perusahaan = models.TextField()
    jobdesk = models.TextField()
    suasana_lingkungan = models.TextField()
    ilmu_terpakai = models.TextField()
    kekurangan_pembelajaran = models.TextField()

    def __str__(self):
        return f"Report for {self.internship.student.user.username} on {self.report_date}"