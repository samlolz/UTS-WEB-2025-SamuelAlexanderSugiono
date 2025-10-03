from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import LoginForm, StudentRegistrationForm, InternshipConfirmationForm, MonthlyReportForm
from .models import StudentProfile, Internship
from django.http import HttpResponse

# --- Dummy Data (for demonstration) ---
job_vacancies = [
    {"company": "Perusahaan A", "position": "Web Developer"},
    {"company": "Perusahaan B", "position": "Data Analyst"},
    {"company": "Perusahaan C", "position": "UX Designer"},
]

certificate_data = {
    "name": "Mahasiswa Prasmul", "nim_prodi": "0012345 - S1 Business",
    "jabatan": "Data Science Intern", "divisi": "Analytics", "perusahaan": "Tech Corp",
    "periode": "Aug 2025 - Dec 2025", "nilai_konversi": "A"
}
# --- End of Dummy Data ---


def register_view(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            # Create User account
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = User.objects.create_user(username=email, email=email, password=password)
            
            # Create Student Profile
            profile = form.save(commit=False)
            profile.user = user
            profile.save()
            
            return redirect('login')
    else:
        form = StudentRegistrationForm()
    return render(request, 'coop_app/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                # Add error message for invalid login
                return render(request, 'coop_app/login.html', {'form': form, 'error': 'Invalid credentials'})
    else:
        form = LoginForm()
    return render(request, 'coop_app/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='/login/')
def dashboard_view(request):
    return render(request, 'coop_app/dashboard.html')


@login_required(login_url='/login/')
def vacancies_view(request):
    return render(request, 'coop_app/vacancies.html', {'vacancies': job_vacancies})


@login_required(login_url='/login/')
def confirm_internship_view(request):
    if request.method == 'POST':
        form = InternshipConfirmationForm(request.POST, request.FILES)
        if form.is_valid():
            internship = form.save(commit=False)
            # Link to the current student's profile
            internship.student = request.user.studentprofile
            internship.save()
            return redirect('dashboard')
    else:
        form = InternshipConfirmationForm()
    return render(request, 'coop_app/internship_confirmation.html', {'form': form})


@login_required(login_url='/login/')
def report_view(request):
    # Cek apakah mahasiswa sudah punya data magang yang terkonfirmasi
    try:
        student_internship = Internship.objects.get(student=request.user.studentprofile)
        has_internship = True
    except Internship.DoesNotExist:
        # Jika tidak ada data magang, tandai sebagai False
        has_internship = False

    # Jika belum ada data magang, tampilkan halaman dengan pesan khusus
    if not has_internship:
        return render(request, 'coop_app/monthly_report.html', {'has_internship': False})

    # Jika sudah ada data magang, proses form seperti biasa
    if request.method == 'POST':
        form = MonthlyReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.internship = student_internship
            report.save()
            return redirect('dashboard')
    else:
        form = MonthlyReportForm()
    
    return render(request, 'coop_app/monthly_report.html', {'form': form, 'has_internship': True})


@login_required(login_url='/login/')
def certificate_view(request):
    return render(request, 'coop_app/certificate.html', {'cert': certificate_data})

@login_required(login_url='/login/')
def download_certificate_view(request):
    # Data sertifikat (kita gunakan data dummy yang sama)
    cert = certificate_data
    
    # Siapkan konten file teks
    content = f"""
    SERTIFIKAT CO-OPERATIVE PROGRAM
    
    Nama: {cert['name']}
    NIM/Prodi: {cert['nim_prodi']}
    
    Telah melaksanakan magang sebagai:
    {cert['jabatan']}
    
    Di Divisi {cert['divisi']}, {cert['perusahaan']}
    Selama periode: {cert['periode']}
    
    Dengan ini dinyatakan telah lulus.
    
    Nilai Konversi: {cert['nilai_konversi']}
    """
    
    # Buat response HTTP yang memberitahu browser untuk men-download file
    response = HttpResponse(content, content_type='text/plain')
    response['Content-Disposition'] = 'attachment; filename="sertifikat_coop.txt"'
    
    return response

@login_required(login_url='/login/')
def apply_confirmation_view(request):
    return render(request, 'coop_app/apply_confirmation.html')