from django import forms
from django.contrib.auth.models import User
from .models import StudentProfile, Internship, MonthlyReport

class LoginForm(forms.Form):
    """Form for user login."""
    username = forms.EmailField(
        label="Outlook Email",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Outlook Email....'})
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password....'})
    )

class StudentRegistrationForm(forms.ModelForm):
    """Form for new student registration."""
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Outlook....'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password....'}))

    class Meta:
        model = StudentProfile
        fields = ['nim', 'program_studi', 'angkatan', 'jenis_kelamin', 'kontak_wa', 'bukti_konsultasi', 'bukti_sptjm']
        widgets = {
            'nim': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'NIM....'}),
            'program_studi': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prodi....'}),
            'angkatan': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Angkatan....'}),
            'jenis_kelamin': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Jenis Kelamin....'}),
            'kontak_wa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kontak WA....'}),
            'bukti_konsultasi': forms.FileInput(attrs={'class': 'form-control'}),
            'bukti_sptjm': forms.FileInput(attrs={'class': 'form-control'}),
        }


class InternshipConfirmationForm(forms.ModelForm):
    """Form for confirming an internship."""
    class Meta:
        model = Internship
        fields = ['periode_magang', 'posisi', 'nama_perusahaan', 'alamat_perusahaan', 'bidang_usaha', 'nama_supervisor', 'email_supervisor', 'kontak_wa_supervisor', 'surat_penerimaan']
        widgets = {
            'periode_magang': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Periode....'}),
            'posisi': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Posisi....'}),
            'nama_perusahaan': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Perusahaan....'}),
            'alamat_perusahaan': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Alamat Perusahaan....'}),
            'bidang_usaha': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bidang Usaha....'}),
            'nama_supervisor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Supervisor....'}),
            'email_supervisor': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Supervisor....'}),
            'kontak_wa_supervisor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'WA Supervisor....'}),
            'surat_penerimaan': forms.FileInput(attrs={'class': 'form-control'}),
        }

class MonthlyReportForm(forms.ModelForm):
    """Form for submitting a monthly report."""
    class Meta:
        model = MonthlyReport
        fields = ['profil_perusahaan', 'jobdesk', 'suasana_lingkungan', 'ilmu_terpakai', 'kekurangan_pembelajaran']
        widgets = {
            'profil_perusahaan': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Profil Perusahaan....'}),
            'jobdesk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Jobdesk....'}),
            'suasana_lingkungan': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lingkungan Kerja....'}),
            'ilmu_terpakai': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ilmu yang terpakai'}),
            'kekurangan_pembelajaran': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kekurangan pembelajaran....'}),
        }