from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import WebsiteRequest, JobRequest, JobAssignment

# 1. الصفحة الرئيسية
def home(request):
    return render(request, 'home.html')

# 2. صفحة الخدمات
def services(request):
    return render(request, 'services.html')

# 3. صفحة الأسعار
def pricing(request):
    return render(request, 'pricing.html')

# 4. صفحة من نحن
def about(request):
    return render(request, 'about.html')

# 5. صفحة طلب موقع
def order(request):
    if request.method == "POST":
        try:
            WebsiteRequest.objects.create(
                name=request.POST.get("name"),
                email=request.POST.get("email"),
                package=request.POST.get("package"),
                website_type=request.POST.get("website_type"),
                description=request.POST.get("description", "")
            )
            return redirect('success_page')
        except Exception as e:
            messages.error(request, "حدث خطأ أثناء إرسال طلبك.")
    return render(request, "order.html")

# 6. صفحة طلب وظيفة
def job(request):
    if request.method == "POST":
        try:
            JobRequest.objects.create(
                name=request.POST.get("name"),
                email=request.POST.get("email"),
                skills=request.POST.get("skills"),
                portfolio=request.POST.get("portfolio"),
                description=request.POST.get("description", "")
            )
            return redirect('success_page')
        except Exception as e:
            messages.error(request, "فشل إرسال طلب التوظيف.")
    return render(request, "job.html")

# 7. صفحة النجاح (التي كانت مفقودة وتسبب الخطأ)
def success_page(request):
    return render(request, "success.html")

# 8. لوحة الموظف
@login_required
def employee_dashboard(request):
    jobs = JobAssignment.objects.all().order_by('-created')
    if request.method == "POST":
        job_id = request.POST.get("job_id")
        job_obj = get_object_or_404(JobAssignment, id=job_id)
        if not job_obj.assigned_to:
            job_obj.assigned_to = request.user
            job_obj.save()
            messages.success(request, f"تم حجز المهمة '{job_obj.title}'")
        return redirect('employee_dashboard')
    return render(request, "employee_dashboard.html", {"jobs": jobs})
