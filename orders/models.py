from django.db import models
from django.contrib.auth.models import User

# خيارات أنواع الباقات ونوع الموقع لضمان دقة البيانات
PACKAGE_CHOICES = [
    ('basic', 'الباقة الاقتصادية (30$)'),
    ('pro', 'الباقة الاحترافية (120$)'),
    ('custom', 'مشروع مخصص'),
]

SITE_TYPES = [
    ('business', 'موقع شركة'),
    ('store', 'متجر إلكتروني'),
    ('blog', 'مدونة'),
    ('landing', 'صفحة هبوط'),
]

class WebsiteRequest(models.Model):
    """نموذج طلبات إنشاء المواقع من العملاء"""
    name = models.CharField(max_length=100, verbose_name="اسم العميل")
    email = models.EmailField(verbose_name="البريد الإلكتروني")
    package = models.CharField(max_length=20, choices=PACKAGE_CHOICES, verbose_name="الباقة")
    website_type = models.CharField(max_length=20, choices=SITE_TYPES, verbose_name="نوع الموقع")
    description = models.TextField(verbose_name="تفاصيل المشروع")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الطلب")

    class Meta:
        verbose_name = "طلب موقع"
        verbose_name_plural = "طلبات المواقع"
        ordering = ['-created']

    def __str__(self):
        return f"{self.name} - {self.get_website_type_display()}"


class JobRequest(models.Model):
    """نموذج طلبات الانضمام للفريق من المطورين"""
    name = models.CharField(max_length=100, verbose_name="اسم المتقدم")
    email = models.EmailField(verbose_name="البريد الإلكتروني")
    skills = models.CharField(max_length=255, verbose_name="المهارات")
    portfolio = models.URLField(max_length=500, verbose_name="رابط معرض الأعمال")
    description = models.TextField(blank=True, verbose_name="نبذة إضافية")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ التقديم")

    class Meta:
        verbose_name = "طلب توظيف"
        verbose_name_plural = "طلبات التوظيف"
        ordering = ['-created']

    def __str__(self):
        return self.name


class JobAssignment(models.Model):
    """نموذج المهام البرمجية المتاحة للموظفين"""
    title = models.CharField(max_length=200, verbose_name="عنوان المهمة")
    description = models.TextField(verbose_name="وصف المهمة")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="ميزانية المشروع")
    assigned_to = models.ForeignKey(
        User, 
        null=True, 
        blank=True, 
        on_delete=models.SET_NULL, 
        related_name="my_jobs",
        verbose_name="الموظف المسؤول"
    )
    is_approved = models.BooleanField(default=False, verbose_name="تمت الموافقة/التسليم")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ النشر")

    class Meta:
        verbose_name = "مهمة برمجية"
        verbose_name_plural = "المهام البرمجية"
        ordering = ['-created']

    def __str__(self):
        status = "✅" if self.is_approved else "⏳"
        return f"{status} {self.title}"
